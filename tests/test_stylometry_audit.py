import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
AUDIT_SCRIPT = REPO_ROOT / "skills" / "humanize-prose" / "scripts" / "stylometry_audit.py"
BUILD_ZIPS_SCRIPT = REPO_ROOT / "scripts" / "build_release_zips.py"

ALLOWED_PLUGIN_KEYS = {
    "name", "displayName", "description", "logo", "suggestedPrompts",
    "version", "author", "homepage", "repository", "disabled",
}

ALLOWED_SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def run_cli(
    md_text: str,
    extra_args: list[str] | None = None,
    encoding: str = "utf-8",
    suffix: str = ".md",
) -> subprocess.CompletedProcess:
    with tempfile.NamedTemporaryFile("wb", suffix=suffix, delete=False) as tf:
        tf.write(md_text.encode(encoding))
        tmp = tf.name
    try:
        return subprocess.run(
            [sys.executable, str(AUDIT_SCRIPT), tmp, *(extra_args or [])],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    finally:
        os.unlink(tmp)


def run_json(
    md_text: str,
    extra_args: list[str] | None = None,
    encoding: str = "utf-8",
    suffix: str = ".md",
) -> dict:
    res = run_cli(md_text, [*(extra_args or []), "--json"], encoding=encoding, suffix=suffix)
    assert res.returncode == 0, f"CLI failed ({res.returncode}): {res.stderr}"
    return json.loads(res.stdout)


class TestPackagingAndSpec(unittest.TestCase):
    def test_plugin_json_schema(self) -> None:
        data = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(set(data.keys()) - ALLOWED_PLUGIN_KEYS, set())
        self.assertIsInstance(data["repository"], str)
        self.assertTrue((REPO_ROOT / data["logo"]).is_file())
        self.assertLessEqual(len(data.get("suggestedPrompts", [])), 3)

    def test_skill_frontmatter_standard_keys(self) -> None:
        for skill_dir in (REPO_ROOT / "skills").iterdir():
            if not skill_dir.is_dir():
                continue
            text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
            m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
            self.assertIsNotNone(m, f"Missing YAML frontmatter in {skill_dir.name}")
            fm = m.group(1)
            keys = set(re.findall(r"^([a-zA-Z0-9_-]+):", fm, re.M))
            self.assertEqual(keys - ALLOWED_SKILL_KEYS, set(), f"Non-standard frontmatter keys in {skill_dir.name}: {keys}")
            self.assertIn(f"name: {skill_dir.name}", fm)

    def test_build_release_zips_universal_web_and_full(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            res = subprocess.run(
                [sys.executable, str(BUILD_ZIPS_SCRIPT), "--out-dir", td],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 0, f"build_release_zips.py failed: {res.stderr}")

            # 1. Default humanize-prose.zip MUST be 100% pure Markdown (zero scripts/ or .py) for Web UIs
            hp_web = Path(td) / "humanize-prose.zip"
            self.assertTrue(hp_web.is_file())
            with zipfile.ZipFile(hp_web) as zf:
                names = zf.namelist()
                self.assertIn("humanize-prose/SKILL.md", names)
                self.assertIn("humanize-prose/references/patterns-en.md", names)
                self.assertIn("humanize-prose/references/patterns-zh.md", names)
                self.assertIn("humanize-prose/references/narrative-dialogue.md", names)
                self.assertIn("humanize-prose/references/revision-mode.md", names)
                for n in names:
                    self.assertNotIn("\\", n)
                    self.assertTrue(n.startswith("humanize-prose/"), f"Bad root dir: {n}")
                    self.assertTrue(n.endswith(".md"), f"Non-Markdown file leaked into web ZIP: {n}")
                    self.assertNotIn("scripts/", n)
                skill_md = zf.read("humanize-prose/SKILL.md").decode("utf-8")
                self.assertIn("name: humanize-prose", skill_md)
                self.assertNotIn("stylometry_audit", skill_md)
                self.assertNotIn("scripts/", skill_md)

            # 2. humanize-prose-with-scripts.zip MUST include scripts/stylometry_audit.py and zero __pycache__
            hp_full = Path(td) / "humanize-prose-with-scripts.zip"
            self.assertTrue(hp_full.is_file())
            with zipfile.ZipFile(hp_full) as zf:
                names = zf.namelist()
                self.assertIn("humanize-prose/SKILL.md", names)
                self.assertIn("humanize-prose/references/narrative-dialogue.md", names)
                self.assertIn("humanize-prose/references/revision-mode.md", names)
                self.assertIn("humanize-prose/scripts/stylometry_audit.py", names)
                for n in names:
                    self.assertNotIn("__pycache__", n)
                    self.assertFalse(n.endswith(".pyc"))

            # 3. academic-originality.zip MUST be 100% pure Markdown
            ao_zip = Path(td) / "academic-originality.zip"
            self.assertTrue(ao_zip.is_file())
            with zipfile.ZipFile(ao_zip) as zf:
                names = zf.namelist()
                self.assertIn("academic-originality/SKILL.md", names)
                for n in names:
                    self.assertTrue(n.startswith("academic-originality/"))
                    self.assertTrue(n.endswith(".md"))


class TestMarkdownParserIntegrity(unittest.TestCase):
    def test_tight_headings_not_dropped(self) -> None:
        doc = "## Intro\nThis is a plain paragraph right under the heading.\n### Details\nAnother paragraph directly below.\n"
        r = run_json(doc, ["--lang", "en"])
        self.assertEqual(r["paragraphs"], 2)
        self.assertEqual(r["sentences"], 2)

    def test_wrapped_bullets_and_plus_bullets(self) -> None:
        doc = "+ First bullet line\n  wrapped continuation with delve.\n- Second bullet\n"
        r = run_json(doc, ["--lang", "en"])
        self.assertEqual(r["paragraphs"], 0)
        self.assertEqual(len(r["glossy_hits"]), 1)

    def test_blockquotes_math_footnotes_and_nested_fences_ignored(self) -> None:
        doc = (
            "## Methods\n\n"
            "> This quoted text says delve, pivotal, and moreover; it must be ignored.\n\n"
            "$$\n"
            "f(x; \\theta) = \\sum_{i=1}^n x_i\n"
            "$$\n\n"
            "Inline math $g(a; b) = 1$ stays clean, and our budget is $100 with a sample (n = 120) and (p=0.01).\n\n"
            "**Figure 1:** Latency breakdown across queues.\n\n"
            "````markdown\n"
            "```python\n"
            "delve = 1; pivotal = 2\n"
            "```\n"
            "Still inside outer fence: moreover; ---\n"
            "````\n\n"
            "[^1]: Footnote with delve and pivotal.\n"
        )
        r = run_json(doc, ["--lang", "en", "--profile", "plain"])
        self.assertEqual(r["score"], 0, f"Unexpected hits: {r}")
        self.assertEqual(r["prose_semicolons"], 0)
        self.assertEqual(r["non_cite_parens"], 0)
        self.assertEqual(len(r["mid_prose_bolds"]), 0)
        self.assertEqual(len(r["setext_traps"]), 0)

    def test_utf8_bom_frontmatter_and_start_preserves_limitations(self) -> None:
        doc = (
            "---\n"
            "title: BOM Test\n"
            "---\n\n"
            "## Limitations\n\n"
            "Further research is needed across device tiers.\n\n"
            "### Sample Size\n\n"
            "Despite these limitations, our sample remains informative.\n"
        )
        r = run_json(doc, ["--lang", "en", "--start", "## Limitations"], encoding="utf-8-sig")
        self.assertEqual(len(r["setext_traps"]), 0)
        self.assertEqual(len(r["defensive_hits"]), 0, f"Nested Limitations subheading falsely flagged: {r['defensive_hits']}")


class TestEnglishRegexFixes(unittest.TestCase):
    def test_dead_regexes_plurals_wrapups_and_fronted_ing(self) -> None:
        doc = (
            "## Abstract\n\n"
            "This isn't just a UI tweak; it's a paradigm shift. Specifically, our pipelines, frameworks, and architectures "
            "were evaluated, appraised, and scrutinized solely for marginally better latency. "
            "Unfortunately, these results may potentially help to some extent. "
            "Overall, these results justify wider adoption.\n\n"
            "## Notes\n\n"
            "Nothing broke during the test. Training took two hours. Caching reduced load. The script backs up logs daily.\n"
        )
        r_plain = run_json(doc, ["--lang", "en", "--profile", "plain"])
        self.assertGreaterEqual(len(r_plain["false_contrast_hits"]), 1)
        self.assertGreaterEqual(len(r_plain["syn_cycle_hits"]), 2)
        self.assertGreaterEqual(len(r_plain["wrapup_hits"]), 1)
        self.assertTrue(any("specifically," in w.lower() for _, _, w in r_plain["plain_c2_hits"]))
        self.assertTrue(any("scrutinized" in w.lower() for _, _, w in r_plain["plain_c2_hits"]))
        self.assertEqual(len(r_plain["fronted_ing_hits"]), 0, f"Capitalized nouns falsely flagged: {r_plain['fronted_ing_hits']}")
        self.assertEqual(len(r_plain["glossy_hits"]), 0, f"'backs up' falsely flagged: {r_plain['glossy_hits']}")

        r_formal = run_json(doc, ["--lang", "en", "--profile", "formal"])
        self.assertEqual(len(r_formal["plain_c2_hits"]), 0)
        self.assertLess(r_formal["score"], r_plain["score"])

    def test_consecutive_fronted_ing_chain_caught_on_short_doc(self) -> None:
        doc = (
            "## Discussion\n\n"
            "Maintaining low latency requires tight budgets. Converting desktop policies rarely succeeds. "
            "Auditing mobile libraries reveals fixed byte quotas.\n"
        )
        r = run_json(doc, ["--lang", "en"])
        self.assertEqual(len(r["fronted_ing_hits"]), 3)
        self.assertGreaterEqual(len(r["fronted_ing_chains"]), 1)

    def test_v36_english_parity_wrapups_footnotes_and_formal_neutrality(self) -> None:
        # 1. Plain empirical closers must NOT trigger WRAPUP_CLOSER_RE; explicit/moralizing wrap-ups MUST trigger
        emp_doc = (
            "## Results\n\n"
            "We benchmarked four edge boards under fixed thermal limits.[^1] "
            "Batching reduced queue wait time across every workload.[2] "
            "These results show that batching cuts latency by 14% on ARM CPUs.\n\n"
            "Temperature logs ran for three hours without fan throttling. "
            "The reviewer called it \"a steady baseline.\" "
            "\"Another run confirmed it.\" This evidence suggests a clock drift after 40 minutes.\n"
        )
        r_emp = run_json(emp_doc, ["--lang", "en", "--profile", "plain"])
        self.assertEqual(len(r_emp["wrapup_hits"]), 0, f"Plain empirical closer falsely flagged: {r_emp['wrapup_hits']}")
        self.assertEqual(r_emp["sentences"], 7, f"Footnote/quote sentence split broken: {r_emp['sentences']}")
        self.assertEqual(len(r_emp["wall_sents"]), 0, f"Merged sentences caused fake wall: {r_emp['wall_sents']}")

        # 2. Register-camouflaged false contrasts and true moralizing wrap-ups ARE caught
        camo_doc = (
            "## Analysis\n\n"
            "Far from being merely an archival footnote, this charter reshaped local tax collection. "
            "Rather than simply cutting overhead, the protocol embodies a lasting architectural shift. "
            "These findings underscore why caution is needed.\n"
        )
        r_camo = run_json(camo_doc, ["--lang", "en", "--profile", "formal"])
        self.assertGreaterEqual(len(r_camo["false_contrast_hits"]), 2, f"Missed camouflaged false contrasts: {r_camo['false_contrast_hits']}")
        self.assertEqual(len(r_camo["wrapup_hits"]), 1, f"Missed moralizing wrap-up: {r_camo['wrapup_hits']}")

        # 3. Formal profile does NOT penalize legal/humanities whereas/yet contrast ratio or ordinary parentheticals
        formal_doc = (
            "## Legal Review\n\n"
            "Whereas earlier courts favored broad immunity (see Chapter 2), later panels narrowed liability (a clear pivot), yet admiralty benches kept narrow carve-outs (in salvage claims).\n\n"
            "While regional statutes allowed flexible filing (under Section 4), federal clerks enforced strict deadlines (with rare waivers), whereas appellate judges tolerated minor omissions (such as missing middle initials).\n\n"
            "Councils debated charter scope (a recurring clash), yet crown lawyers rejected local petitions (especially on port tolls), while merchant guilds sought written guarantees (recorded in guild rolls).\n\n"
            "Whereas northern charters taxed grain shipments (at flat rates), southern ports exempted coastal vessels (under older decrees), yet customs officers still audited cargo manifests (at every harbor).\n\n"
            "While parliament revised maritime tariffs (twice in ten years), provincial assemblies delayed compliance (citing local shortages), whereas treasury auditors demanded quarterly ledgers (signed by two witnesses).\n\n"
            "Whereas town magistrates oversaw local weights (using brass standards), royal inspectors checked grain silos (each autumn), yet harbor masters retained separate ledgers (stored in customs vaults).\n"
        )
        r_plain = run_json(formal_doc, ["--lang", "en", "--profile", "plain"])
        r_formal = run_json(formal_doc, ["--lang", "en", "--profile", "formal"])
        self.assertTrue(r_plain["contrast_balance"]["over_formal"])
        self.assertGreater(r_plain["score"], r_formal["score"])
        self.assertEqual(r_formal["score"], 0, f"Formal profile over-penalized formal contrast/parens: {r_formal}")


class TestChineseRegexAndScoringFixes(unittest.TestCase):
    def test_monotonic_signpost_scoring(self) -> None:
        base_body = "测试环境保持恒定参数，结果记录于实验日志中。" * 80
        doc_6 = "## 正文\n\n" + "值得注意的是，这是观察结果。".join([""] * 7) + base_body
        doc_10 = "## 正文\n\n" + "值得注意的是，这是观察结果。".join([""] * 11) + base_body
        r6 = run_json(doc_6, ["--lang", "zh", "--profile", "general"])
        r10 = run_json(doc_10, ["--lang", "zh", "--profile", "general"])
        self.assertGreater(r10["score"], r6["score"], f"Non-monotonic signpost score: 6->{r6['score']}, 10->{r10['score']}")

    def test_zh_academic_vs_general_and_doc_alignment(self) -> None:
        doc = (
            "## 摘要\n\n"
            "尽管本研究存在数据集规模有限、机型单一等诸多不足，该方法通过动态分片，从而减少重复计算，进而提升推理效率。"
            "该方案实现了速度与精度的有机统一和深度融合，显著提升了推理效率，但仍有待进一步验证。\n\n"
            "## 文献综述\n\n"
            "围绕端侧推理优化，国内外学者开展了大量探索。张明等[1]研究了量化压缩。李华[2]分析了延迟波动。\n\n"
            "## 正常说明\n\n"
            "原因如下：实验数据表明误差下降，说明局部位置信息不可省略。\n\n"
            "## 局限性\n\n"
            "### 硬件范围\n\n"
            "跨设备泛化仍有待进一步验证，存在一定局限性。\n"
        )
        r_acad = run_json(doc, ["--lang", "zh", "--profile", "academic"])
        self.assertGreaterEqual(len(r_acad["defensive_hits"]), 2)
        self.assertFalse(any("局限性" in h or "硬件范围" in h for _, h, _ in r_acad["defensive_hits"]))
        self.assertGreaterEqual(len(r_acad["causal_slide_hits"]), 1)
        self.assertGreaterEqual(len(r_acad["academic_shell_hits"]), 3)
        self.assertGreaterEqual(len(r_acad["lit_rollcall_hits"]), 1)
        # Protected patterns must NOT fire
        self.assertEqual(len(r_acad["cue_colon_hits"]), 0, f"'原因如下：' falsely flagged: {r_acad['cue_colon_hits']}")
        self.assertEqual(len(r_acad["elevation_hits"]), 0, f"Plain '，说明' falsely flagged: {r_acad['elevation_hits']}")

        # General mode skips Chinese academic-only detectors
        r_gen = run_json(doc, ["--lang", "zh", "--profile", "general"])
        self.assertEqual(len(r_gen["causal_slide_hits"]), 0)
        self.assertEqual(len(r_gen["academic_shell_hits"]), 0)
        self.assertEqual(len(r_gen["lit_rollcall_hits"]), 0)

    def test_v36_multi_genre_neutrality_and_footnote_parsing(self) -> None:
        # 1. Empirical STEM / Mainland social science causal closers must NOT trigger ZH_WRAPUP_CLOSER_RE
        empirical_doc = (
            "## 实验分析\n\n"
            "模型在四类终端上完成基准测试[^1]。我们在固定功耗下记录了中位延迟与显存峰值[^2]。"
            "这表明在 N=120 时批处理能够降低通信开销。\n\n"
            "对照组保持相同采样频率。传感器日志记录了连续三小时的温度漂移。"
            "这些数据说明误差源于时钟同步偏移。\n"
        )
        r_emp = run_json(empirical_doc, ["--lang", "zh", "--profile", "academic"])
        self.assertEqual(len(r_emp["wrapup_hits"]), 0, f"Plain empirical causal closer falsely flagged: {r_emp['wrapup_hits']}")
        self.assertEqual(r_emp["sentences"], 6, f"Markdown footnote broke sentence split: {r_emp['sentences']}")

        # 2. General / popular science / policy explainer glosses ('即指', '换句话说', '也就是说') must NOT be penalized
        explainer_doc = (
            "## 概念解读\n\n"
            "报告中提到的「边缘推理」，即指在手机、车载终端或网关等本地设备直接完成模型运算，无需回传云端。\n\n"
            "所谓「冷启动延迟」，换句话说就是服务休眠后首次响应的等待时间。业内常说的「双轨制」，也就是说两套规则在同一体系下并行运作。\n"
        )
        r_exp_gen = run_json(explainer_doc, ["--lang", "zh", "--profile", "general"])
        self.assertEqual(len(r_exp_gen["gloss_explainer_hits"]), 0, f"General explainer falsely flagged: {r_exp_gen['gloss_explainer_hits']}")
        self.assertEqual(r_exp_gen["score"], 0, f"Unexpected score on general explainer: {r_exp_gen}")

        r_exp_acad = run_json(explainer_doc, ["--lang", "zh", "--profile", "academic"])
        self.assertEqual(len(r_exp_acad["gloss_explainer_hits"]), 0, f"Legitimate concept glosses falsely flagged in academic: {r_exp_acad['gloss_explainer_hits']}")

        # 3. Genuine moralizing wrap-ups & repeated patronizing '意思是' quote translations in academic prose ARE caught
        ai_wrap_doc = (
            "## 讨论\n\n"
            "朝廷推行了语言改革[^1]，意思是官场不再使用旧语。随后又颁布礼制条文[^2]，意思是统一官员服饰。"
            "这清楚说明单靠政令难以持久。\n\n"
            "另一组史料记录了地方治理的调整。边疆部族保留了原有游牧习惯。他的经历充分表明坚持传统的重要性。\n"
        )
        r_ai = run_json(ai_wrap_doc, ["--lang", "zh", "--profile", "academic"])
        self.assertEqual(len(r_ai["wrapup_hits"]), 2, f"Expected 2 moralizing wrap-ups, got: {r_ai['wrapup_hits']}")
        self.assertEqual(len(r_ai["gloss_explainer_hits"]), 0)  # no closing quote before comma

        ai_quote_gloss_doc = (
            "## 文献分析\n\n"
            "诏书要求「断诸北语」[^1]，意思是朝堂停说旧语。史书又称「因俗而治」[^2]，意思是分区管理。"
            "凡此皆见，这项制度具有深远影响。\n"
        )
        r_qg = run_json(ai_quote_gloss_doc, ["--lang", "zh", "--profile", "academic"])
        self.assertEqual(len(r_qg["gloss_explainer_hits"]), 2, f"Expected 2 academic quote glosses, got: {r_qg['gloss_explainer_hits']}")
        self.assertEqual(len(r_qg["wrapup_hits"]), 1, f"Expected '凡此皆见…深远影响' wrap-up hit, got: {r_qg['wrapup_hits']}")


class TestCompareOutAndEncoding(unittest.TestCase):
    def test_out_flag_and_utf16_compare_and_fail_on(self) -> None:
        before_doc = "## Abstract\n\nWhile preliminary, this study does not claim to solve caching to some extent. Further research is needed.\n"
        after_doc = "## Abstract\n\nAdaptiveLRU cuts P95 latency by 23% on three Android phones.\n"
        with tempfile.TemporaryDirectory() as td:
            before_json = os.path.join(td, "before.json")
            utf16_json = os.path.join(td, "before_utf16.json")

            r1 = run_cli(before_doc, ["--lang", "en", "--out", before_json, "--fail-on", "borderline"])
            self.assertEqual(r1.returncode, 1)  # Borderline/fail exits 1 when --fail-on set
            self.assertTrue(os.path.isfile(before_json))

            # Simulate Windows PowerShell 5.1 '>' UTF-16 LE BOM redirection
            utf8_txt = Path(before_json).read_text(encoding="utf-8")
            Path(utf16_json).write_bytes(utf8_txt.encode("utf-16"))

            r2 = run_cli(after_doc, ["--lang", "en", "--compare", utf16_json])
            self.assertEqual(r2.returncode, 0, f"UTF-16 --compare failed: {r2.stderr}")
            self.assertIn("BEFORE vs AFTER COMPARISON", r2.stdout)
            self.assertIn("Opener Diversity:", r2.stdout)
            self.assertIn("Defensive Writing", r2.stdout)

            # Profile mismatch warning
            r3 = run_cli(after_doc, ["--lang", "en", "--profile", "formal", "--compare", before_json])
            self.assertIn("WARNING: Profile mismatch", r3.stdout)


class TestV37NarrativeTxtEncodingAndBatch(unittest.TestCase):
    def test_gb18030_decoding_and_binary_nul_rejection(self) -> None:
        gb_text = "雨停之后，值班室只亮着一盏台灯。\n老周把钥匙放到柜台上，没有多问。\n"
        r = run_json(gb_text, ["--lang", "zh", "--profile", "narrative"], encoding="gb18030", suffix=".txt")
        self.assertEqual(r["lang"], "zh")
        self.assertEqual(r["profile"], "narrative")
        self.assertEqual(r["score"], 0)

        with tempfile.NamedTemporaryFile("wb", suffix=".txt", delete=False) as tf:
            tf.write(b"abc\x00\x00\x00def\x00\x00\x00ghi")
            tmp = tf.name
        try:
            res = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), tmp],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 2)
            self.assertIn("NUL", res.stderr)
        finally:
            os.unlink(tmp)

    def test_single_newline_txt_layout_vs_wrapped_markdown(self) -> None:
        txt_chapter = (
            "门廊里的感应灯灭了。\n"
            "他停在台阶边。\n"
            "“钥匙呢？”她问。\n"
            "“在门卫那儿。”\n"
            "雨点敲在铁皮棚上。\n"
            "两人都没再说话。\n"
        )
        r_txt = run_json(txt_chapter, ["--lang", "zh", "--profile", "narrative"], suffix=".txt")
        self.assertEqual(r_txt["paragraphs"], 6, f"Single-newline TXT should split into 6 paragraphs, got {r_txt['paragraphs']}")
        self.assertEqual(r_txt["dialogue_para_count"], 2)

        wrapped_md = "## Intro\nThis is a long sentence that wraps across\ntwo physical lines in Markdown.\n"
        r_md = run_json(wrapped_md, ["--lang", "en"], suffix=".md")
        self.assertEqual(r_md["paragraphs"], 1)

    def test_narrative_profile_isolation_and_dialogue_protection(self) -> None:
        # 1. Natural crisp dialogue must NOT trigger staccato or short-narration run warnings
        clean_dialogue = (
            "“钥匙呢？”她问。\n"
            "“在门卫那儿。”\n"
            "“现在去拿。”\n"
            "“行。”\n"
        )
        r_clean = run_json(clean_dialogue, ["--lang", "zh", "--profile", "narrative"], suffix=".txt")
        self.assertEqual(r_clean["score"], 0, f"Clean dialogue falsely penalized: {r_clean}")
        self.assertEqual(len(r_clean["staccato_hits"]), 0)
        self.assertEqual(r_clean["longest_narration_short_run"], 0)
        self.assertEqual(r_clean["dialogue_para_count"], 4)

        # 2. Sloppy AI fiction triggers narrative detectors & locators while skipping academic-only rules
        sloppy_fiction = (
            "林舟停住脚步。他知道自己不能再退。\n"
            "林舟停住脚步。她意识到局势已经变了。\n"
            "林舟停住脚步。他心里明白今天必须表态，心中涌起一阵酸楚。\n"
            "他没有立刻回话，而是抿了抿嘴，喉结微微滚动，指尖轻轻蜷起，缓缓移开视线。\n"
            "他的第一反应不是躲开。风吹过来。\n"
            "巷口很静。\n"
            "灯没亮。\n"
            "门锁着。\n"
            "门后没人。\n"
            "该方案通过引入自适应机制，从而降低了损耗，进而显著提升了效能，实现了深度融合。\n"
        )
        r_narr = run_json(sloppy_fiction, ["--lang", "zh", "--profile", "narrative"], suffix=".txt")
        self.assertGreaterEqual(len(r_narr["narrative_contrast_hits"]), 2)
        self.assertGreaterEqual(len(r_narr["micro_action_hits"]), 4)
        self.assertGreaterEqual(len(r_narr["mental_restate_hits"]), 4)
        self.assertGreaterEqual(r_narr["longest_narration_short_run"], 4)
        self.assertTrue(any(lead == "林舟停住" for lead, _ in r_narr["repeated_para_leads"]))
        self.assertTrue(any(st == "林舟停住脚步。" for st, _ in r_narr["repeated_short_sents"]))
        # Academic-only detectors must stay silent in narrative profile
        self.assertEqual(len(r_narr["causal_slide_hits"]), 0)
        self.assertEqual(len(r_narr["academic_shell_hits"]), 0)
        self.assertGreater(r_narr["score"], 16)

        # 3. Reverse firewall: Academic profile must NOT trigger narrative detectors
        r_acad = run_json(sloppy_fiction, ["--lang", "zh", "--profile", "academic"], suffix=".txt")
        self.assertEqual(len(r_acad["narrative_contrast_hits"]), 0)
        self.assertEqual(len(r_acad["micro_action_hits"]), 0)
        self.assertEqual(len(r_acad["mental_restate_hits"]), 0)
        self.assertGreaterEqual(len(r_acad["causal_slide_hits"]), 1)

    def test_directory_batch_audit_and_guardrails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "ch01.txt").write_text("雨停之后，老周推开库房铁门检查封条。\n", encoding="utf-8")
            (root / "ch02.md").write_text("## 第二章\n\n他站在柜台前核对清单。\n", encoding="utf-8")
            (root / "ch03_bad.txt").write_text(
                "他没有立刻说话，而是抿了抿嘴，喉结动了动，指尖微微蜷起，瞳孔骤然一缩，呼吸一滞，缓缓移开视线。\n"
                "他的第一反应不是反驳，而是沉默。他知道自己输了，她明白没退路，他意识到一切晚了，心中涌起一阵寒意。\n",
                encoding="utf-8",
            )
            git_dir = root / ".git"
            git_dir.mkdir()
            (git_dir / "ignored.md").write_text("delve pivotal tapestry\n", encoding="utf-8")

            res = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), str(root), "--lang", "zh", "--profile", "narrative", "--json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 0, f"Batch JSON failed: {res.stderr}")
            data = json.loads(res.stdout)
            self.assertTrue(data["batch"])
            self.assertEqual(len(data["files"]), 3)
            self.assertFalse(any(".git" in f["file"] for f in data["files"]))

            res_fail = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), str(root), "--lang", "zh", "--profile", "narrative", "--fail-on", "fail"],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res_fail.returncode, 1)
            self.assertIn("BATCH STYLOMETRY AUDIT", res_fail.stdout)

            res_bad_flag = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), str(root), "--out", str(root / "out.json")],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res_bad_flag.returncode, 2)


class TestV38HumanPreservationWeakVerbsAndDogfood(unittest.TestCase):
    def test_clean_human_essay_with_modal_particles_passes_cleanly(self) -> None:
        human_essay = (
            "## 凌晨五点记事\n\n"
            "昨晚写完接口已经一点多了吧，倒在沙发上本来想眯十分钟，结果直接睡到了天亮。"
            "桌上那杯茶早凉透了呢，喝一口怪涩的，但总算把脑子叫醒了。\n\n"
            "其实做小工具就是这样啊，平时看起来全是琐碎活儿，真跑顺了又觉得省心。"
            "此外，把边界条件提前写进测试里，后来返工少了一大半。\n"
        )
        r = run_json(human_essay, ["--lang", "zh", "--profile", "general"])
        self.assertEqual(r["score"], 0, f"Clean human essay falsely penalized: {r}")

    def test_weak_verb_shells_profile_isolation_and_conjunction_review(self) -> None:
        padded_doc = (
            "## 项目复盘\n\n"
            "团队先对历史日志进行讨论，再对旧流程进行优化，并对异常单据加以说明，最后由值班组予以处理并作出决定。\n"
        )
        r_gen = run_json(padded_doc, ["--lang", "zh", "--profile", "general"])
        self.assertGreaterEqual(len(r_gen["weak_verb_hits"]), 4)
        self.assertGreaterEqual(r_gen["score"], 6)

        # Academic profile keeps weak-verb shells as 0-penalty Review-Only so formal Chinese papers are not over-penalized
        r_acad = run_json(padded_doc, ["--lang", "zh", "--profile", "academic"])
        self.assertGreaterEqual(len(r_acad["weak_verb_hits"]), 4)
        self.assertEqual(r_acad["score"], 0, f"Academic profile should not hard-penalize weak verbs: {r_acad}")

        # Dense explicit conjunctions in long prose (>400 chars) trigger Review-Only warning (0 hard penalty)
        conj_doc = (
            "## 说明\n\n"
            + (
                "小张和小李整理了文档，并且补充了案例，同时核对了接口，但是时间较紧，因此先发初稿，而且明天继续更新，然而部分细节仍待确认，以及还要补截图。"
                * 7
            )
            + "\n"
        )
        r_conj = run_json(conj_doc, ["--lang", "zh", "--profile", "general"])
        self.assertTrue(r_conj["conj_dense_warn"], f"Expected conj_dense_warn on dense conjunctions: {r_conj}")

    def test_dogfooding_self_scan_on_repo_readmes(self) -> None:
        # Strip illustrative quoted examples, code spans, tables, and HTML blocks before scanning our own docs
        def _strip_illustrative(md: str) -> str:
            lines: list[str] = []
            in_fence = False
            for raw in md.splitlines():
                s = raw.strip()
                if s.startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence or s.startswith("|") or s.startswith("<") or s.startswith(">"):
                    continue
                cleaned = re.sub(r"`[^`]+`", "", raw)
                cleaned = re.sub(r'"[^"\n]{1,120}"', "", cleaned)
                cleaned = re.sub(r"“[^”\n]{1,120}”|「[^」\n]{1,120}」", "", cleaned)
                lines.append(cleaned)
            return "\n".join(lines) + "\n"

        en_readme = _strip_illustrative((REPO_ROOT / "README.md").read_text(encoding="utf-8"))
        r_en = run_json(en_readme, ["--lang", "en", "--profile", "formal"])
        self.assertLessEqual(r_en["score"], 6, f"README.md failed dogfooding self-scan: {r_en}")

        zh_readme = _strip_illustrative((REPO_ROOT / "README.zh-CN.md").read_text(encoding="utf-8"))
        r_zh = run_json(zh_readme, ["--lang", "zh", "--profile", "general"])
        self.assertLessEqual(r_zh["score"], 6, f"README.zh-CN.md failed dogfooding self-scan: {r_zh}")

        tw_readme = _strip_illustrative((REPO_ROOT / "README.zh-TW.md").read_text(encoding="utf-8"))
        r_tw = run_json(tw_readme, ["--lang", "zh", "--profile", "general"])
        self.assertLessEqual(r_tw["score"], 6, f"README.zh-TW.md failed dogfooding self-scan: {r_tw}")


class TestV381BilingualParityCrossValidation(unittest.TestCase):
    def test_en_narrative_profile_dialogue_protection_and_firewall(self) -> None:
        clean_en_dialogue = (
            '"Where is it?" she asked.\n\n'
            '"Second drawer."\n\n'
            '"Grab it now."\n\n'
            '"Fine."\n'
        )
        r_clean = run_json(clean_en_dialogue, ["--lang", "en", "--profile", "narrative"])
        self.assertEqual(r_clean["score"], 0, f"Clean EN dialogue falsely penalized: {r_clean}")
        self.assertEqual(len(r_clean["staccato_hits"]), 0)
        self.assertEqual(r_clean["dialogue_para_count"], 4)

        sloppy_en_fiction = (
            "Maya didn't immediately reply; instead, she let out a breath she didn't know she had been holding. "
            "Her eyes widened and her jaw clenched as she swallowed hard.\n\n"
            "Her first instinct wasn't to run. She couldn't shake the feeling that something was off, "
            "and a wave of dread washed over her as she realized that she had left the ledger open.\n\n"
            "He stopped.\n\n"
            "The hall was dark.\n\n"
            "No one answered.\n\n"
            "The door stayed shut.\n"
        )
        r_narr = run_json(sloppy_en_fiction, ["--lang", "en", "--profile", "narrative"])
        self.assertGreaterEqual(len(r_narr["narrative_contrast_hits"]), 2)
        self.assertGreaterEqual(len(r_narr["micro_action_hits"]), 4)
        self.assertGreaterEqual(len(r_narr["mental_restate_hits"]), 3)
        self.assertGreaterEqual(r_narr["longest_narration_short_run"], 4)
        self.assertGreater(r_narr["score"], 12)

        # Reverse firewall: plain academic profile must NOT fire EN narrative detectors
        r_plain = run_json(sloppy_en_fiction, ["--lang", "en", "--profile", "plain"])
        self.assertEqual(len(r_plain["narrative_contrast_hits"]), 0)
        self.assertEqual(len(r_plain["micro_action_hits"]), 0)
        self.assertEqual(len(r_plain["mental_restate_hits"]), 0)

    def test_en_human_essay_with_contractions_and_trailing_noun_clean(self) -> None:
        human_en = (
            "## Late Night Fix\n\n"
            "I don't usually debug parsers at midnight, but we've seen the same bug twice this week. "
            "It's mostly boring edge cases like empty brackets, trailing whitespace, and mixed line endings.\n\n"
            "Once we added three small unit tests, the build stayed green for the rest of the sprint.\n"
        )
        r = run_json(human_en, ["--lang", "en", "--profile", "plain"])
        self.assertEqual(r["score"], 0, f"Clean human EN essay falsely penalized: {r}")
        self.assertEqual(len(r["ing_tail_hits"]), 0, f"', trailing' noun falsely flagged: {r['ing_tail_hits']}")

    def test_en_and_zh_weak_verbs_and_unattributed_claims_symmetry(self) -> None:
        en_doc = (
            "## Review\n\n"
            "We perform an analysis of queue logs in order to make a decision on timeouts, "
            "due to the fact that retries spiked. Many studies show that small caches drift quickly.\n\n"
            "Previous studies suggest similar drift on mobile boards (Smith, 2024).\n"
        )
        r_plain = run_json(en_doc, ["--lang", "en", "--profile", "plain"])
        self.assertGreaterEqual(len(r_plain["weak_verb_hits"]), 4)
        self.assertGreaterEqual(r_plain["score"], 6)
        self.assertEqual(len(r_plain["unattributed_claim_hits"]), 1)  # cited sentence NOT flagged

        r_formal = run_json(en_doc, ["--lang", "en", "--profile", "formal"])
        self.assertGreaterEqual(len(r_formal["weak_verb_hits"]), 4)
        self.assertEqual(r_formal["score"], 0, f"Formal EN should keep weak verbs 0-penalty: {r_formal}")
        self.assertEqual(len(r_formal["unattributed_claim_hits"]), 1)

        zh_doc = (
            "## 综述\n\n"
            "研究表明小样本下延迟波动较大。另有研究指出该方法在弱网下更稳健[1]。\n"
        )
        r_zh = run_json(zh_doc, ["--lang", "zh", "--profile", "academic"])
        self.assertEqual(len(r_zh["unattributed_claim_hits"]), 1)  # only uncited sentence flagged
        self.assertEqual(r_zh["score"], 0)  # strictly 0-penalty Review-Only

    def test_zh_synonym_cycling_mid_prose_bold_and_stat_cannon_parity(self) -> None:
        zh_acad = (
            "## 实验结果\n\n"
            "该公司在季度报告中说明了研发投入，这家企业同步调整了供应链，该机构也公开了测试方案。"
            "团队在正文里直接嵌入了 **核心指标** 强调。\n\n"
            "测试覆盖12台机型，平均延迟18.4ms，P95为24.1ms，P99达31.2ms，峰值内存2.4GB，均值1.8GB，"
            "带宽420MB，帧率60FPS，功耗4.2W，温度41.5度，丢包率0.3%，重试次数5次，吞吐量840次，对比基准差值14.6%。\n"
        )
        r_acad = run_json(zh_acad, ["--lang", "zh", "--profile", "academic"])
        self.assertGreaterEqual(len(r_acad["syn_cycle_hits"]), 1)
        self.assertEqual(len(r_acad["mid_prose_bolds"]), 1)
        self.assertEqual(len(r_acad["stat_cannon_hits"]), 1)
        self.assertGreaterEqual(r_acad["score"], 6)

        # General profile keeps synonym cycling, skips academic-only mid-prose bold & stat-cannon penalties
        r_gen = run_json(zh_acad, ["--lang", "zh", "--profile", "general"])
        self.assertGreaterEqual(len(r_gen["syn_cycle_hits"]), 1)
        self.assertEqual(len(r_gen["mid_prose_bolds"]), 0)
        self.assertEqual(len(r_gen["stat_cannon_hits"]), 0)


class TestV39HumanCorpusCalibrationAndShortSummaryLock(unittest.TestCase):
    def test_short_zh_summary_exempt_from_conjunction_warning(self) -> None:
        short_summary = (
            "作者借引文表達了一個觀點：機械人並非萬能的，在面對涉及價值觀的問題時總會力不從心。"
            "因為罪犯危害治安，而警察維護穩定，因此人會優先救警察；不過機械人只依循既定規則，"
            "所以未必能符合人類判斷。\n"
        )
        r = run_json(short_summary, ["--lang", "zh", "--profile", "general"])
        self.assertFalse(r["conj_dense_warn"], f"Short summary <=400 chars must not trigger conj_dense_warn: {r}")
        self.assertEqual(r["score"], 0)

    def test_formal_en_wall_threshold_and_plain_making_not_false_positive(self) -> None:
        formal_43w = (
            "While the protagonist does deserve sympathy because of the prejudice he faces in Venice "
            "and the personal losses he endures throughout the trial, he also reveals a merciless side "
            "that puts him in a position where the audience expects some real measure of retribution.\n"
        )
        r_formal = run_json(formal_43w, ["--lang", "en", "--profile", "formal"])
        self.assertEqual(len(r_formal["wall_sents"]), 0, f"43w formal sentence should pass under 48w limit: {r_formal}")
        self.assertEqual(r_formal["score"], 0)

        plain_making = (
            "Though she is reasonably upset about her inability to choose a suitor, "
            "her attitude toward the guests is rude and judgmental, making her imperfect.\n"
        )
        r_plain = run_json(plain_making, ["--lang", "en", "--profile", "plain"])
        self.assertEqual(len(r_plain["ing_tail_hits"]), 0, f"Plain ', making' should not false-flag: {r_plain}")
        self.assertEqual(r_plain["score"], 0)

    def test_second_order_sheen_review_only_locators(self) -> None:
        en_sheen = (
            "The character resists reduction to a simple villain. "
            "The play holds prejudice in unresolved tension with revenge, so judgment settles cleanly on neither side.\n"
        )
        r_en = run_json(en_sheen, ["--lang", "en", "--profile", "formal"])
        self.assertGreaterEqual(len(r_en["second_order_sheen_hits"]), 2)
        self.assertEqual(r_en["score"], 0)  # strictly 0-penalty Review-Only

        zh_sheen = (
            "春日的生機反倒成了空城荒廢的明證，孤痛也就更無處可藏。"
            "我們不應將全面拆建視作唯一出路，唯有以樓宇復修承接其他舊樓的改善需求，問題才能真正緩解。\n"
        )
        r_zh = run_json(zh_sheen, ["--lang", "zh", "--profile", "general"])
        self.assertGreaterEqual(len(r_zh["second_order_sheen_hits"]), 3)
        self.assertEqual(r_zh["score"], 0)  # strictly 0-penalty Review-Only


if __name__ == "__main__":
    unittest.main()

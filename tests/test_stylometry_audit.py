import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
AUDIT_SCRIPT = REPO_ROOT / "skills" / "humanize-prose" / "scripts" / "stylometry_audit.py"

ALLOWED_PLUGIN_KEYS = {
    "name", "displayName", "description", "logo", "suggestedPrompts",
    "version", "author", "homepage", "repository", "disabled",
}

ALLOWED_SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def run_cli(md_text: str, extra_args: list[str] | None = None, encoding: str = "utf-8") -> subprocess.CompletedProcess:
    with tempfile.NamedTemporaryFile("wb", suffix=".md", delete=False) as tf:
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


def run_json(md_text: str, extra_args: list[str] | None = None, encoding: str = "utf-8") -> dict:
    res = run_cli(md_text, [*(extra_args or []), "--json"], encoding=encoding)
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


if __name__ == "__main__":
    unittest.main()

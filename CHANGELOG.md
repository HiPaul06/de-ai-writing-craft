# Changelog

All notable changes to `writing-craft` are documented here.

## [3.7.0] - 2026-12-06
### Added (Zero-Contamination Cross-Genre Architecture + Chinese Narrative & Dialogue)
- **3-Layer Isolation & Synergy Architecture (`humanize-prose` v3.7):**
  - **Layer 1 — Universal Surgical Editing Kernel (`SKILL.md`, `patterns-zh.md`, `patterns-en.md`):** Adds cross-genre upgrades that sharpen *every* genre without stylistic leakage: the **Deletion Test** and **Specificity Test** (`删冗双检`), **Anti-Multi-Layer Restatement** (unifying academic *"metric → restatement → empty tail"* and narrative *"action → inner realization → narrator verdict"*), and a strict **4-Stage Surgical Revision Order** (Freeze healthy paragraphs & lock quantitative baselines/units → Fix hard logic/referents/citation scope first → Surgical pattern & redundancy cuts → Seam read-through with untouched before/after neighbor sentences).
  - **Layer 2 — 4-Genre Matrix with Hard Contamination Firewalls (`SKILL.md`, `genre-playbooks.md`):** Cleanly separates `academic`, `report`, `literary` (essays/reviews/narrative nonfiction profiles with selective scene/dialogue synergy and strict non-fiction factuality), and `narrative` (fiction/novels/scripts/dialogue) so narrative craft never leaks into academic papers or pure reports, while academic rules never falsely penalize crisp dialogue turns.
  - **Layer 3 — On-Demand `references/narrative-dialogue.md`:** Independently authored bilingual-principled, Chinese-specialized narrative & dialogue guide covering **7 Narrative Structure Diagnostics** (bounded POV filtering, single-channel showing, inline context triggering, functional details vs. reflexive micro-action stamps, decision friction vs. SOP-bot characters, literal/physical action verification, task-driven rhythm) and **6 Dialogue Craft Rules** (shared object/units, pressure-driven turns vs. FAQ exposition, emotion via choice/wording, voice from priorities, clear speaker anchoring respecting plain `说`/`问`, dialogue-only read-aloud check).
- **`stylometry_audit.py` v3.7.0 Engineering Upgrades:**
  - **New Chinese `--profile narrative`:** Scoped exclusively to fiction/narrative drafts—skips academic-only detectors and protects dialogue exchanges from short-sentence staccato false positives; adds calibrated narrative detectors (negative-beat false contrasts, clustered micro-action clichés, clustered omniscient mental-restate tags) plus Review-Only locators (non-dialogue consecutive short-paragraph runs, median paragraph length, repeated 4-char paragraph leads, repeated short sentences, dialogue paragraph counts, and dense cue frequency checks).
  - **GB18030 / UTF-32 BOM Decoding & NUL-Byte Guard:** Safely reads legacy Chinese GBK/GB18030 `.txt` files and UTF-32/UTF-16/UTF-8 BOM files while rejecting binary files with abnormal NUL bytes.
  - **Auto Single-Newline `.txt` Layout (`--layout auto|markdown|lines`):** Automatically detects single-newline Chinese plain-text chapters without breaking hard-wrapped Markdown or English prose.
  - **Multi-File & Directory Batch Mode:** Accepts multiple file paths or directories to recursively audit `.md`/`.txt` collections with per-file summaries, aggregate PASS/BORDERLINE/FAIL counts, JSON batch output, and `--fail-on` CI support while preserving 100% single-file backward compatibility.
- **Packaging, Web Prompt & Tests:** Updated `scripts/build_release_zips.py` (automatically packaging `references/narrative-dialogue.md` into both universal script-free `humanize-prose.zip` and full `humanize-prose-with-scripts.zip`), upgraded `web-prompts/writing-craft-web-prompt.md` to v3.7, and expanded `tests/test_stylometry_audit.py` to cover GB18030/NUL handling, single-newline `.txt` auto-layout, `--profile narrative`, zero academic/general cross-contamination, and directory batch auditing.

## [3.6.1] - 2026-11-30
### Fixed (Web / Desktop Skills Compatibility)
- **Eliminated script-rejection errors on script-free Web Skills platforms (Gemini Web/Mac, ChatGPT, and Claude without Code Execution):** Made the default Release archive `humanize-prose.zip` a **100% pure-Markdown, zero-script universal skill** (`humanize-prose/SKILL.md` + `references/*.md`, automatically adapting the audit workflow to semantic self-audit with zero `scripts/` or `.py` files), preventing platforms that block executable code in custom skills from rejecting the entire `humanize-prose` package.
- **Preserved full Python sandbox option:** Added `humanize-prose-with-scripts.zip` as a companion Release asset for Claude Web/Desktop users with **Code execution and file creation** enabled (or other Python sandboxes). Source repository paths (`skills/humanize-prose/scripts/stylometry_audit.py`) for CLI/Agent tools (`git clone`, `npx skills add`) remain 100% unchanged and backward-compatible.

### Added
- **`scripts/build_release_zips.py`:** Zero-dependency reproducible Release ZIP packager that builds and validates `humanize-prose.zip` (pure Markdown), `humanize-prose-with-scripts.zip` (full), and `academic-originality.zip` (pure Markdown) with POSIX paths and build-time assertions.
- **Tests & Docs:** Added `test_build_release_zips_universal_web_and_full` in `tests/test_stylometry_audit.py`, updated English / Simplified Chinese / Traditional Chinese READMEs and `web-prompts/README.md` with clear universal vs. sandbox ZIP instructions, and fixed outdated `(v3.4.0)` directory-tree comments.

## [3.6.0] - 2026-11-30
### Fixed (Multi-Genre Neutrality & False-Positive Elimination)
- **Eliminated single-genre over-bias from `humanize-prose`:** Restored cross-disciplinary balance in `references/style-dna.md` (Section 3 now separates universal academic mechanics from optional STEM/Empirical vs. Humanities discipline lenses) and updated `references/genre-playbooks.md` and `references/patterns-zh.md` so one regional or humanities aesthetic (e.g., Hong Kong semi-classical prose, zero parentheses/semicolons, or forced A-vs-B polemics) is never forced onto Mainland empirical papers, STEM reports, business memos, journalism, or separate-example essays.
- **`stylometry_audit.py` v3.6.0 regex, parser & profile scoping fixes (EN + ZH parity):**
  - **Chinese:** Tightened `ZH_WRAPUP_CLOSER_RE` so plain empirical causal conclusions (`这表明在 N=120 时延迟下降。`, `这些数据说明误差源于采样噪声。`) are **never** falsely penalized, while keeping moralizing/hype wrap-up closers (`这清楚说明……`, `XX的经历表明……`, `凡此皆见……`) detected; removed essay-specific vocabulary leakage. Scoped `ZH_GLOSS_EXPLAINER_RE` strictly to `--profile academic` and narrowed it to explicit `意思是` / `即在` so legitimate concept definitions (`即指……`, `换句话说……`, `也就是说……`) in popular science, policy explainers, business memos, and general writing are never falsely penalized. Added multi-genre guidance to the Review-Only `metronome_warn` notice.
  - **English:** Fixed the symmetric false-positive bug in `WRAPUP_CLOSER_RE` so plain empirical reporting sentences (`These results show that batching cuts latency by 14%.`, `This evidence suggests drift after 40 minutes.`) are never falsely penalized while explicit wrap-ups and moralizing verbs remain caught. Added register-camouflaged English false contrasts (`Far from being merely X, ...`, `Rather than simply X, Y represents...`, `More than a mere X, Y embodies...`). Fixed `split_sentences_en` to handle trailing Markdown footnotes `[^1]` and IEEE `[1]` without merging sentences or stripping closing quotes/parentheses, updated `sent_skeleton_en` citation detection for `[^1]`/`[1]`, removed duplicate `"Testing"` in `FRONTED_ING_EXCLUDE`, and scoped `formal_contrast_warn` and `non_cite_parens` hard penalties strictly to `--profile plain` so formal humanities, legal, and editorial English are never over-penalized.

### Added
- **`humanize-prose` v3.6 bilingual discourse guardrails (`SKILL.md`, `patterns-en.md`, `patterns-zh.md`, `author-voice-profile.md`, `genre-playbooks.md`):** Added **Prompt-Focus Supremacy** (preventing polemic hijacking or forced A-vs-B showdowns on separate-example or neutral empirical prompts), **Register Camouflage** awareness (EN & ZH), **Twin-Template Section Openings**, **All-Harmony Paragraph Closings** check, and **Analytical Dwell-Time vs. Citation/Footnote Parade** guidance under high-ratio compression.
- **`academic-originality` Live Source Verification & Citation Firewall (`SKILL.md` + `references/citation-integrity.md`):**
  - Added 6-part **Live Source Verification Protocol**: No Snippet-Only Verification, 4 "Fake-Accessible" HTTP 200 Traps (login/paywall 200, Archive.org borrow-locks, 0-byte PDFs, wrong-file PDFs), 3-Tier Source Authority Hierarchy (preferring institutional repositories and open university/national library scans over wikis/content farms), Secondary-Quote Firewall, Edition/Censorship/Revision Discipline (e.g., *Siku Quanshu* alterations vs. earlier manuscripts and dual-edition transparency), and Evidence Checklist Standard.
  - Added **Citation Style Anti-Hybridization Firewall** (clean separation of APA 7 vs APA 6 vs Chicago/Chinese humanities notes vs GB/T 7714) and **Clause-Level Attribution Scope Audit**.
- **Tests:** Added multi-genre Chinese regression tests in `tests/test_stylometry_audit.py` verifying zero false positives on empirical causal clauses and general explainer definitions, Markdown footnote `[^1]` boundary handling, and academic wrap-up/gloss detection.

## [3.5.0] - 2026-11-29
- Added `Voice Transfer ≠ Structure Copy` and workspace-isolation guardrails in `references/style-dna.md`, compression pendulum & citation-prose register alignment guidance in `references/patterns-zh.md`, and Markdown footnote `[^1]` parsing fixes + Chinese paragraph-end wrap-up and strawman-opener checks in `stylometry_audit.py`.

## [3.4.0] - 2026-11-28
### Fixed
- **Windows PowerShell compatibility:** Added `--out <file.json>` to `stylometry_audit.py` and automatic UTF-16 / UTF-8-SIG BOM sniffing when reading Markdown files and `--compare` snapshots (preventing PowerShell 5.1 `>` UTF-16LE crashes).
- **Markdown parser integrity:** Replaced blank-line splitting with a line-based state machine so tight headings (`## Heading\nText`), wrapped bullet lines, `+ ` bullets, nested multi-backtick fences, blockquotes (`> ...`), LaTeX math (`$...$` / `$$...$$`), footnotes (`[^1]:`), and figure/table captions (`**Figure 1:**`, `**表1**`) are handled accurately without silent prose loss or false positives.
- **Section-aware Limitations tracking:** Preserved start heading text under `--start`, added missing-marker warnings, and propagated `Limitations / 局限性` context down to nested subheadings (`### ...`).
- **Regex & scoring fixes:** Fixed non-monotonic Chinese signpost scoring cliff, dead comma-`\b` regexes (`specifically,`), dead single-char Chinese opener branch (`当`/`當`), plural/inflected English synonym cycling, `WRAPUP_CLOSER_RE` (`Overall, these...`), `EN_FALSE_CONTRAST_RE` (`isn't just ...; it's ...`), non-adjacent Chinese concession-first openers, GB/T 7714 numeric roll-calls (`张明等[1]研究了…`), and `FRONTED_ING_RE` false positives on common capitalized nouns (`Nothing`, `Training`, `Caching`, etc.).
- **Doc-script alignment:** Removed contradictions on `原因如下：`, bare `，说明了`, `**Figure 1:**`, `backs up`, and `--profile general` Chinese scoping.
- **Cross-agent spec compliance:** Removed non-standard `triggers:` YAML key from `SKILL.md` frontmatter, tightened `description: >-` formatting, and aligned `plugin.json` `repository` string format.

### Added
- **Blind-critic prose guardrails:** Explicit protection for Abstract rhetorical arc & authorship (`our / 本文提出`), citation-scope preservation when splitting/merging sentences, crisp scholarly verb protection (`incur`, `degrade`, `port`), and anti-over-scrubbing checks.
- **Auditor ergonomics:** Printed exact paragraph snippets for every scored metric in both EN and ZH CLI reports, added normalized sentence-opener entropy (`0–100%`), complete `--compare` metric coverage with mismatch warnings, length-scaled thresholds, and optional `--fail-on` CI exit codes.
- **Repository quality:** Added zero-dependency `tests/test_stylometry_audit.py` (`unittest`), `README.md` before/after + `--compare` demo, and `.docx`/`.tex` Pandoc conversion guide.

## [3.3.0] - 2026-11-28
- Added bilingual **Anti-Defensive Writing (反防御性写作)** rules across all skill docs and section-aware defensive-hedging / limitation-bleed detection in `stylometry_audit.py`.

## [3.2.0] - 2026-11-28
- Added Chinese academic parity (3-step causal slides, boilerplate shells, subject-position rotation, literature roll-call synthesis, low-entropy paragraph checks, CNKI/VIP false-positive triage) and `--compare` diff mode.
- Added optional 8-dimension **Style DNA** extractor & 4 de-caricatured non-academic presets (`references/style-dna.md`).

## [3.1.0] - 2026-11-28
- Desanitized repository for public open-source release, switched Chinese output to auto-mirror user script, added offline Chinese auditing to `stylometry_audit.py`, and added standalone prompts for ChatGPT / Gemini / Claude Web (`web-prompts/`).

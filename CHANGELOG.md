# Changelog

All notable changes to `writing-craft` are documented here.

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

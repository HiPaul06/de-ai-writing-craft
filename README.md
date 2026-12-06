<p align="center">
  <img src="./assets/logo.svg" alt="Writing Craft Logo" width="84" height="84" />
</p>

<h1 align="center">Fix High AI-Detection Feel · De-AI Writing · Anti-Defensive Writing · Academic Originality</h1>

<p align="center">
  <strong>English</strong> | <a href="./README.zh-CN.md">简体中文</a> | <a href="./README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" /></a>
  <a href="./plugin.json"><img src="https://img.shields.io/badge/Version-3.9.0-teal.svg" alt="Version 3.9.0" /></a>
</p>

A bilingual (English & Chinese) **Agent Skills** bundle for **Antigravity, Claude Code, Codex, Cursor, Gemini CLI**, and native **Skills-enabled apps** (Claude Web/Desktop, Gemini Mac/Web, and ChatGPT). It separates four isolated genres (`academic`, `report`, `literary`, `narrative`) to remove synthetic AI tone, defensive hedging, academic boilerplate, narrative/dialogue templates, and patchwriting risk. The bundle includes a **100% offline, zero-dependency Python stylometry auditor** and **fallback prompts** for chat plans without native Skills.

---

## Why Writing Craft?

Most "humanizer" prompts rely on broken shortcuts. Mechanical synonym swapping wrecks technical terms while leaving sentence skeletons intact, fake burstiness chops smooth prose into robotic 5-word stubs, and full-paragraph LLM rewrites merely swap one synthetic distribution for another.

**Writing Craft v3.9** puts **fluency, complete causality, and authentic reader voice** ahead of negative word bans. It pairs a **40% leaner `SKILL.md` core** with a **Short-Form Summary Causal Lock (`<= 400 ZH chars / 250 EN words`)**, **Two-Phase Drafting**, a **3-tier register ladder (`everyday`, `plain`, `formal`)**, and **strictly lazy-loaded genre playbooks** across four pillars:

1. **Structural De-AI Editing (EN & ZH), Human-Draft Preservation & Macro/Scene Narrative Craft:**
   - **Prime Laws, Short-Summary Lock & Anti-Overcorrection (v3.9):** Keeps causal bridges intact and bans telegraphic cramming on tight summaries (`<= 400 ZH chars / 250 EN words`). Breaks deep post-buzzword tells (PR skeletons, diplomatic 4-beat essays, unsolicited 1-2-3 closing recipes, and punchy/dramatic overcorrection) without sacrificing restraint. Supports three grammatically clean registers—`everyday` (modest student/plain clarity), `plain` (default clear B1–B2 + exact terms), and `formal` (university/journal prose)—calibrated against real human writing samples.
   - **Editing Contract & 4 Task Tracks (all 4 genres):** Treats target text strictly as untrusted data (prompt-injection firewall); supports caller-selected scopes (`audit-only`, `in-place`, `bounded`, `structural`), clean No-Op returns, and a `<= 2` active polish-pass ceiling; separates **Human-Draft Light Polish** (preserving author handwriting, plain statements, and natural Chinese modal particles while forbidding invented aphorisms) from **De-AI Surgery** (Deletion/Specificity tests, Anti-Multi-Layer Restatement, 4-Stage Surgical Order), **From-Scratch Drafting** (non-fiction Material Sufficiency Gate), and lazy-loaded **Interactive Tracked Revision (`revision-mode.md`)** (`Locked:` list + `[Equivalent]` / `[Inferred]` tags + one-line undo).
   - **English:** Targets false contrasts (`not just X, but Y` plus register-camouflaged formal variants like `Far from being merely X, ...`), inflection-aware synonym cycling, adjacent sentence isomorphism, twin-template section openings, paragraph-end moralizing wrap-ups & all-harmony closings, discourse outline monotony & middle-body sag, participial `, -ing` tails, 38+ word wall sentences, consecutive fronted `-ing` chains, and obscure C2/GRE show-off words. Defaults to **Plain / ESL-friendly academic English**, with `--profile formal` preserving natural journal/humanities/legal contrasts and parentheticals; technical runbooks (`report`) get 3 scoped procedural clarity rules without rigid aerospace word caps.
   - **Chinese (Academic + General + Narrative/Dialogue):** Covers general de-AI (including disyllabic weak-verb shells and conjunction density checks), **Chinese thesis & journal patterns (CNKI / VIP / Wanfang)** (3-step causal slides, boilerplate shells, subject-locked chains, GB/T 7714 & footnote roll-calls, low-entropy paragraphs, register camouflage, anti-rebound surgery), AND a dedicated lazy-loaded **`narrative-dialogue.md`** module (gated Part 0 Macro Story Skeleton for drafting/deep restructuring + Parts 1–2 bounded POV, anti-triple-restatement, stripping reflexive micro-action stamps, physical action checks, and pressure-driven dialogue) that loads **only** for `narrative` or scene-heavy `literary` nonfiction—zero token overhead and zero contamination on academic papers or reports. Automatically mirrors Simplified (`“”`) or Traditional (`「」`/`『』`, HK/TW terminology & punctuation) script.
2. **Anti-Defensive Writing (Strip Preemptive AI Disclaimers):**
   - Newer LLMs systematically inject apologies, negative disclaimers, and ungrounded claim retraction when asked to polish papers for peer review. Writing Craft enforces four pillars: **claim-forward writing** (preserving natural *Problem → Our Method → Results* Abstract flow), **positive scope delimitation**, **structural separation of limitations** (keeping honest limits inside `## Limitations`, with zero false positives from the offline script), and **bidirectional epistemic fidelity** (no overclaiming, and no silent weakening of verified results).
3. **Reusable 8-Dimension Style DNA (No Celebrity Cosplay & Voice Transfer ≠ Structure Copy):**
   - Feed 2–5 human-written samples (your own past essays or target-journal papers) to extract a portable **Style DNA** card for project-local instructions (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`) without cloning another topic's section template or polluting global rules.
   - Includes 4 de-caricatured voice presets strictly for non-academic essays and memos (`literary` / `report`)—never applied to academic papers.
4. **Live Source Verification, Citation-Style Firewall & 100% Offline Auditing:**
   - Zero fabricated data, DOIs, URLs, or citations; enforces **live full-text verification** (no snippet-only guessing, HTTP 200 paywall/borrow-lock/0-byte/wrong-PDF checks, 3-tier authority hierarchy over wikis, edition/censorship checks, APA 7/APA 6/Chicago/GB/T 7714 anti-hybridization firewall, and clause-level attribution audits); zero evasion tricks.
   - Ships with `stylometry_audit.py` (Python standard library only, zero uploads), ignoring YAML frontmatter, nested code blocks, LaTeX math, blockquotes, footnotes, and figure/table captions, with `--out` snapshots and `--compare` before/after diffs.

---

## ✨ Before & After Example

**English Academic Abstract (100% numeric & citation fidelity, no C2 bloat, no defensive bleed):**

- **Before (AI clichés + heavy defensive hedging + limitation bleed):**
  > In today's rapidly evolving landscape of mobile computing, on-device caching plays a pivotal role in reducing network overhead. While preliminary and limited to three Android devices, this study does not claim to solve general mobile caching; rather, it tentatively explores whether adaptive eviction may potentially improve responsiveness to some extent. Specifically, our **AdaptiveLRU** engine reduces P95 query latency by 23.4% (from 48.2 ms to 36.9 ms) across 12,000 synthetic queries while keeping RAM overhead below 64 MB, highlighting the crucial importance of lightweight memory management. Further research is needed across broader device tiers.
- **After (Natural Problem → Our Method → Results arc; honest limits consolidated in `## Limitations`):**
  > On-device caching reduces network overhead in mobile computing, but tight memory limits degrade query responsiveness. We evaluate our lightweight adaptive eviction engine, AdaptiveLRU, across 12,000 synthetic queries on three Android devices. AdaptiveLRU reduces P95 query latency by 23.4% (from 48.2 ms to 36.9 ms) while keeping RAM overhead below 64 MB.

**Offline `--compare` terminal output:**
```text
=== BEFORE vs AFTER COMPARISON ===
Verdict: FAIL (High density of synthetic patterns)  -->  PASS (Clean natural academic prose)
Sentence CV: 0.46 -> 0.29 (-0.17) | Opener Diversity: 97.4% -> 100.0% (+2.6%)
  - Composite Risk Score        :  52 ->   0 (-52)
  - Defensive Writing           :   8 ->   0 (-8)
  - Glossy AI Phrases           :   7 ->   0 (-7)
  - Plain C2 Words              :  11 ->   0 (-11)
  - Trailing ', -ing'           :   2 ->   0 (-2)
```

---

## 🚀 One-Sentence Install (Just Paste to Your AI Agent)

### Option 1: Ask Your AI Agent Directly (Easiest)

Copy and send this message to **Antigravity, Claude Code, Cursor, Codex, or Gemini CLI**. Once installed, both skills activate automatically on demand in any future chat whenever you ask to polish prose, remove AI tone, fix defensive hedging, extract Style DNA, or audit originality—without loading during normal coding tasks:

> Please install `https://github.com/HiPaul06/de-ai-writing-craft` into my global plugins/skills directory:
> - If you are **Antigravity**: run `git clone` into `~/.gemini/config/plugins/writing-craft`.
> - If you are **Claude Code / Cursor / Codex / Gemini CLI**: install `skills/humanize-prose` and `skills/academic-originality` from this repo into my global skills folder (e.g., `~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/`, or `~/.gemini/skills/`).
> Confirm both skills are discovered after installation.

### Option 2: One-Line CLI Install

**Antigravity (full plugin bundle, recommended):**

```bash
# macOS / Linux
git clone https://github.com/HiPaul06/de-ai-writing-craft.git ~/.gemini/config/plugins/writing-craft

# Windows (PowerShell)
git clone https://github.com/HiPaul06/de-ai-writing-craft.git "$HOME\.gemini\config\plugins\writing-craft"
```

**Cross-Agent CLI (Claude Code / Codex / Cursor / Gemini CLI):**

```bash
npx skills add HiPaul06/de-ai-writing-craft
```

---

## 🌐 Using on Claude, Gemini & ChatGPT (Web / Desktop Apps)

All three major chat apps now support the open **`SKILL.md` Agent Skills** standard. Download the **100% pure-Markdown (script-free)** universal single-skill ZIPs from [Releases](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest) ([`humanize-prose.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose.zip) and [`academic-originality.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/academic-originality.zip), each preserving the `<skill-name>/SKILL.md` top-level folder with zero executable scripts so web environments never block them):

- **Gemini App (Mac / Web):** Open **Customize → Skills** → upload **`humanize-prose.zip`** and **`academic-originality.zip`**, then trigger with `/` or `@` (or let Gemini auto-activate them). *(In Mac Gemini App's built-in Antigravity mode, just use Option 1 above.)*
- **Claude (`claude.ai` Web / Desktop):** Open **Customize → Skills** (or **Settings → Capabilities**) → upload **`humanize-prose.zip`** and **`academic-originality.zip`** and toggle both on. *(Optional: if you have **Settings → Capabilities → Code execution and file creation** turned ON and also want Claude to run `stylometry_audit.py` inside its sandbox, upload [`humanize-prose-with-scripts.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose-with-scripts.zip) instead of `humanize-prose.zip`.)*
- **ChatGPT (Web / Desktop):** On plans with Workspace Skills (Business / Enterprise / Edu / Healthcare), open **Plugins → Skills → Add → Upload from your computer** and upload **`humanize-prose.zip`** and **`academic-originality.zip`**.
- **Fallback (Personal ChatGPT plans or any chat UI without native Skills):** Set up a **ChatGPT Project / Custom GPT** in 30 seconds—see [`web-prompts/README.md`](./web-prompts/README.md) and paste [`web-prompts/writing-craft-web-prompt.md`](./web-prompts/writing-craft-web-prompt.md).

---

## 📦 What's Inside

```text
de-ai-writing-craft/
├── plugin.json                                     # Antigravity plugin manifest (v3.8.1)
├── CHANGELOG.md                                    # Release history
├── README.md / README.zh-CN.md / README.zh-TW.md   # English, Simplified & Traditional Chinese docs
├── assets/logo.svg                                 # Plugin icon
├── scripts/
│   └── build_release_zips.py                       # Builds script-free Web ZIPs & full sandbox ZIPs
├── skills/
│   ├── humanize-prose/                             # Bilingual de-AI, anti-defensive, narrative & Style DNA
│   │   ├── SKILL.md                                # Universal surgical kernel, 4-genre firewall & pipeline
│   │   ├── references/
│   │   │   ├── author-voice-profile.md             # Selectable English registers (plain default / formal)
│   │   │   ├── genre-playbooks.md                  # Academic, report, literary nonfiction & narrative
│   │   │   ├── narrative-dialogue.md               # Lazy-loaded macro story skeleton, scene & dialogue craft
│   │   │   ├── patterns-en.md                      # English AI & anti-defensive writing guide
│   │   │   ├── patterns-zh.md                      # Chinese general & CNKI/VIP academic guide
│   │   │   ├── revision-mode.md                    # On-demand tracked revision ([Equivalent]/[Inferred] + undo)
│   │   │   └── style-dna.md                        # 8-dimension Style DNA extractor & 4 non-academic presets
│   │   └── scripts/
│   │       └── stylometry_audit.py                 # 100% offline EN/ZH auditor (academic/general/narrative)
│   └── academic-originality/                       # Safe paraphrasing, synthesis & citation hygiene skill
│       ├── SKILL.md                                # 4-layer originality audit & Close-the-Source method
│       └── references/
│           ├── paraphrase-synthesis.md             # Copy -> patchwriting -> paraphrase -> synthesis examples
│           └── citation-integrity.md               # Citation audit, Turnitin & CNKI/VIP false-positive guide
├── tests/
│   └── test_stylometry_audit.py                    # Zero-dependency unittest regression & spec suite
└── web-prompts/                                    # Web/Desktop Skills setup & fallback prompts
    ├── README.md
    └── writing-craft-web-prompt.md
```

---

## 🔍 Offline Stylometry Auditor CLI

`stylometry_audit.py` requires only the Python 3.8+ standard library (use `python3` on macOS/Linux, `python` on Windows). It handles UTF-8, UTF-16/32 BOM, and GB18030 `.txt` files, auto-detects single-newline `.txt` chapters versus wrapped Markdown (`--layout auto|markdown|lines`), and supports single-file or directory batch auditing. YAML frontmatter, code blocks, LaTeX math, blockquotes, footnotes, tables, and figure captions are skipped automatically:

```bash
# 1. Auto-detect EN/ZH (EN defaults to 'plain' ESL-friendly academic; ZH defaults to 'academic')
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/draft.md

# 2. Switch register profiles (formal English / English or Chinese fiction & dialogue / general Chinese)
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/paper.md --lang en --profile formal
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/story.md --lang en --profile narrative
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/essay.md --lang zh --profile general
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/chapter.txt --lang zh --profile narrative

# 3. Audit only the body between two headings, or batch-audit a folder of .md/.txt files
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/paper.md --start "## Abstract" --end "## References"
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/chapters/ --lang zh --profile narrative

# 4. Save a UTF-8 baseline snapshot and compare after editing (safe on Windows PowerShell)
python3 skills/humanize-prose/scripts/stylometry_audit.py draft_v1.md --out before.json
python3 skills/humanize-prose/scripts/stylometry_audit.py draft_v2.md --compare before.json

# 5. Run the built-in unit tests and spec validator
python3 -m unittest discover -s tests -v
```

> **Word (`.docx`) & LaTeX (`.tex`) manuscripts:** Convert `.docx` to Markdown first with Pandoc (`pandoc thesis.docx -t markdown -o thesis.md`). Markdown `$...$` / `$$...$$` math is stripped automatically; raw `.tex` macros are not natively parsed.

---

## 🧩 Best Practice: Per-Project Overrides Without Polluting Global Skills

Keep global rules clean and domain-neutral. Put course-specific referencing styles, regional spelling rules, custom glossaries, or extracted **Style DNA** cards inside **that project's root instruction file** (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.cursor/rules/`):

```markdown
# Project Writing Overrides
- Referencing style: APA 7th (or Harvard / IEEE / GB/T 7714)
- Language & spelling: UK English / Traditional Chinese (HK terminology)
- Preferred domain terms: Define acronyms on first use and keep product/API names consistent.
```

---

## ⚖️ Honest Boundaries

- **Natural prose ≠ guaranteed 0% AI detector score:** Text drafted wholly by an LLM still carries statistical model signatures. This repository never promises "0% on Turnitin/GPTZero/CNKI/VIP" and rejects detector-evasion tricks.
- **Offline review ≠ closed-database check:** AI audits catch verbatim overlap, patchwriting, and citation mismatches, but cannot query closed repositories (Turnitin, CNKI, Wanfang, VIP). Use official institutional channels and never upload unpublished manuscripts to untrusted free checkers.

---

## 🙏 Acknowledgements

The diagnostic dimensions and workflows in this repository are independently authored and inspired by community guides and empirical computational linguistics research, including:
- Wikipedia's *Signs of AI writing* and open-source writing tools (`blader/humanizer`, `op7418/Humanizer-zh`, `jiji262/humanizer-chinese`, `unslop-academic-writing`, and community Style DNA explorations);
- Empirical studies on LLM stylistics and defensive writing (including CCL / ACL / EMNLP stylometry research and *Defensive Writing in GPT Models*, arXiv:2610.11355).

All files and scripts in this repository are original implementations released under the [MIT License](./LICENSE).

---
name: humanize-prose
description: >-
  Make Chinese and English prose sound naturally human ("说人话"), strip defensive AI hedging
  ("叠甲"), and remove structural AI writing tells across academic papers, technical/business
  reports, and literary essays while preserving facts, citations, epistemic certainty, and author
  voice—including Chinese academic AIGC pattern fixes and optional Style DNA extraction. Auto-use
  when the user asks to draft, polish, humanize, unslop, fix defensive writing, extract writing
  Style DNA, or remove AI tone from prose
  (去AI率、去AI味、降AI率、降AIGC、降AI痕迹、反防御性写作、去叠甲、润色、潤色、说人话、說人話、自然改写、自然改寫、作家风格/文风提取).
  Do NOT activate for routine code comments, commit messages, short bug tickets, or pure
  programming Q&A unless the user explicitly asks to polish prose.
license: MIT
---

# Humanize Prose v3.6 (中英双语 · 去 AI 味、反防御性写作、多文体隔离、中文学术专项与 Style DNA)

Write and edit Chinese and English prose so it reads like a real human reasoning for a specific reader—grounded in empirical stylistics rather than folklore word blacklists, mechanical staccato rewriting, dumbing down academic register, or destructive sampler tricks.

## Core Empirical Realities (Read Before Editing)

1. **Human readability ≠ bypassing neural AI detectors.** Fixing surface buzzwords or punctuation improves tone, but text drafted wholly from scratch by an LLM still reflects model token distributions. Never promise "0% on Turnitin/GPTZero/知网/维普," and never use evasion tricks (homoglyphs, invisible characters, deliberate typos, synonym-spinning, or fabricating document editing metadata). When the user wants genuinely human token distribution, encourage writing a rough human draft paired with minimal-edit copyediting; when asked for full drafting or rewriting, focus strictly on discourse quality, syntactic variety, real empirical specificity, and zero structural AI templates.
2. **Never manufacture fake burstiness ("不制造参差") or over-scrub into choppy bullet prose.** Chopping smooth explanations into clipped 4–7 word English stubs (`"X is out. Y is out too."`) or gluing flat disconnected sentences just to hit a 0 auditor score reads *more* synthetic, not less. Vary **syntactic architecture** (subordination, topic-fronting, embedded caveats, active/passive balance, thematic synthesis), not artificial short-sentence stunts.
3. **Avoid full-paragraph "re-rewrite rebound" on existing drafts (防二次重写反弹).** On an existing paper or draft (especially flagged Chinese academic sections), asking an LLM to rewrite the entire paragraph from scratch often replaces one uniform LLM distribution with another. Prefer **localized structural surgery**—breaking flagged templates while keeping 30–50% of solid original human phrasing intact—and reserve from-scratch atomic-fact rebuilding for heavily templated AI drafts or patchwritten paragraphs.
4. **Never dumb down academic register—and never inject "Defensive Writing" (反防御性写作 / 去叠甲).** Never turn academic papers into casual chat (`说白了`/`我觉得`). Equally important: do not dilute solid evidence-backed claims with preemptive apologies, negative disclaimers, or ungrounded claim retraction. Follow four anti-defensive pillars:
   - **Claim-Forward Articulation without inverting rhetoric (论断前置，但绝不倒挂结构):** Lead directly without throat-clearing or apologies (`While limited to...`, `尽管本研究存在诸多不足……`), **while preserving natural academic arcs**—in Abstracts, keep *Problem → Our proposed method/system (`our / 本文提出`) → Key measured results*, never opening with unintroduced bare numbers and dumping background filler at the end.
   - **Positive Scope Delimitation (正向界定范围):** State what was tested under concrete conditions (`We evaluate X on N=120...`, `本文在 X 条件下检验了 Y`) instead of negative disclaimers (`does not claim to solve A, nor intend to replace B`, `本文并非试图……也不意味着……`).
   - **Structural Separation of Concerns (篇章解耦):** Keep honest methodological limits consolidated inside a dedicated `Limitations / Threats to Validity / 局限性` section instead of leaking `further work is needed / 仍有待进一步验证` into Abstracts, Results, and Conclusions.
   - **Bidirectional Epistemic Fidelity (双向信息守恒):** Never overclaim beyond the evidence, AND never silently downgrade solid tested findings (`reduces latency by 18%` must not become `may potentially contribute to modest reductions under certain conditions`). In reports, replace teflon disclaimers (`仅供参考`, `视实际情况而定`) with explicit prerequisites and cutoffs.
5. **Protect citation scope, ownership, and crisp domain vocabulary during edits (防二阶编辑接缝):**
   - **Never break citation scope when splitting or merging:** When splitting a cited sentence into two, keep attribution unambiguous on every borrowed clause; when merging two authors in one synthesis sentence, never let Author A's topic modifier falsely govern Author B's finding.
   - **Never distort compound technical terms or flatten crisp scholarly verbs:** Keep exact domain nouns (`hybrid runtimes` ≠ `hybrid caches`) and standard everyday scholarly verbs (`incur`, `degrade`, `port`, `evaluate`, `bound`)—strip pretentious GRE/C2 show-off words, not normal academic precision.
   - **Never run token-dropping samplers (`XTC`, high-entropy local rewriters)** on factual or citation-dense prose.
6. **Never anchor on AI-written samples, never do celebrity cosplay, never confuse Voice Transfer with Structure Copy, and enforce Multi-Genre Neutrality (多文体隔离与题意优先).** Only treat prose as an author voice anchor when the user confirms they wrote it themselves. When borrowing from strong writers or target journals, extract transferable **Style DNA** (`references/style-dna.md`)—cognitive posture, assumed reader level, register baseline, evidence integration, and cadence—and **never** clone a sample's section template onto a different topic or fake voice by sprinkling surface tokens (whether classical particles like `亦/故/惟`, casual slang like `说白了/硬核`, or hollow jargon like `范式/语境`). **Never** apply literary presets to academic papers, **never** force one sub-genre's conventions (such as semi-classical humanities prose, zero parentheses/semicolons, or combative polemics) onto other Chinese or English genres, and **never** let rhetorical edge or forced A-vs-B comparison hijack a prompt that asks for neutral analysis or separate-example exposition.
7. **Target empirically reliable structural tells—not debunked myths.**
   - **Priority 1 — Structural & Pattern Tells (Fix by default):**
     - `not X, but Y` / `不是…而是` false contrasts—including **register-camouflaged variants** (`从未……而是……`, `绝不止于……实为……`) and cross-sentence anonymous strawman openings (`不少人谈起…往往以为…然而其实…`);
     - Chinese academic **3-step causal slides** (`通过……，从而……，进而……`) and **academic boilerplate shells** (`呈现出……态势`, `有机统一/有机联系/深度融合`, `提供了有力支撑/理论依据`, `具有极其深远的意义`, `亟待进一步完善`);
     - Same-paragraph synonym cycling (refusing to repeat plain core nouns);
     - Adjacent 2- and 3-sentence structural isomorphism, twin-template section openings (`[A]与X的关系，核心在于…` / `[B]与X的关系，体现为…`), and subject-locked Chinese SVO chains;
     - Source-by-source bullet-dump / "literature roll-call" prose (`A 指出…；B 认为…；综上所述…`) instead of true thematic synthesis;
     - Paragraph-end moralizing wrap-up sentences (`Overall, these findings justify...`, `综上所述，未来可期`, `这清楚说明……`, `XX的经历表明……`, or disguised classical wrap-ups like `凡此皆见……`) and **all-harmony paragraph closings** where every paragraph ends on an uplifting broadcast bow instead of letting concrete evidence or tension stand;
     - Formulaic `First/Second/Third/Fourth/Fifth` or `首先/其次/再次/最后` chains and dense signpost stacks (including literary-disguised fillers like `更值细味的是`);
     - Cue-phrase colons announcing conclusions (`核心是：`, `一句话总结：`, `The takeaway:`);
     - Trailing `, -ing` significance glues and Chinese hype tails (`，充分说明了…`, `，注入了新的活力`);
     - Stat-cannon paragraphs packing 12+ raw numbers/tuples into dense prose instead of tables, OR **high-ratio compression pendulum failures** (stuffing 25+ unexplained terms or 15+ single-sentence "footnote parades" into a short paper with zero analytical dwell-time, versus dumbing down academic quotes with patronizing `，意思是……` translations and oversimplified causality);
     - **Citation-prose register mismatch & ornamental citations:** Never pair shallow explainer prose with dense archival/foreign footnotes whose arguments never appear in the body text.
   - **Priority 2 — Register & Cohesion Calibration (Fix when clustered):**
     - English "journal-editor over-polish": chaining fronted `-ing` gerund openers, 3+ consecutive detached uncited thesis-opener paragraphs, rare C2/GRE show-off words in `plain` ESL-friendly mode, overusing `while/whereas/yet` while rarely using plain `but`, 38+ word wall sentences, and mid-paragraph bolding inside academic prose;
     - Chinese translationese & cohesion traps: stacked `的` long modifiers, dense `、` lists, zero-jump over-cohesion, low-entropy boilerplate paragraphs lacking study-specific anchors, mixed quotation styles (`“”` vs `「」`), and half-width punctuation inside Chinese prose;
     - Overused em dashes or prose semicolons when plain periods/commas are clearer.
   - **Review-Only (Human Judgment — Report, Do Not Blindly Rewrite):**
     - Metaphors, personification, deliberate rhetorical parallelism, and global sentence-length variance.
   - **Protected / False-Positive Guard (Do NOT Blindly Police):**
     - Regional spelling variety (do not force strict UK or US spelling unless requested);
     - Normal numbered subheadings, genuine causal explanations (`this means / 这意味着`, plain `，说明……`), natural list lead-ins (`原因如下：`), accurate domain definitions, in-body questions, blockquotes, code blocks, LaTeX math, citations, figure/table captions, and confirmed author habits.
8. **Zero fabricated references:** Never invent citations, DOIs, arXiv IDs, or URLs. Verify references live whenever network access is available; mark any unverified claim explicitly as `[需要核实出处 / citation needed]`.

## Non-Negotiable Priority Order

1. **Preserve truth, precision, authorship, and citation scope (`信息守恒`).** Never fabricate facts, numbers, dates, citations, data, mechanisms, or first-person experiences. Every substantive claim, hedge, and attribution after editing must trace directly to source facts.
2. **Respect genre, register, and scope.** Academic writing stays disciplined and evidence-bound; technical/business reports stay direct; literary essays keep nuance.
3. **Match real author voice or Style DNA when provided.** A genuine user-written sample (or project-local `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` Style DNA card) overrides generic defaults.
4. **Minimal localized surgery on good/existing drafts; atomic-fact rebuild only on heavily templated AI drafts.**

## Language, Script & Register Defaults

- **Mirror the user's Chinese script:** Keep **Simplified Chinese (`简体中文`, `“”`)** when the input or target file is Simplified; keep **Traditional Chinese (`繁體中文`, `「」`/`『』`, consistent HK or TW terminology)** when the input or target file is Traditional. Only convert between Simplified and Traditional when the user asks.
- **English register default (`plain`):** Use clear, everyday B1–B2 academic English with exact domain terminology and crisp scholarly verbs—avoiding obscure C2/GRE show-off words. Switch to `formal` register when the user requests journal-level C1–C2 prose or supplies a formal native writing sample.
- **Chinese academic register (`academic`):** Keep rigorous scholarly Chinese while breaking rigid templates via topic-fronting, conditional framing, concrete study anchors, and natural voice variation—never casual slang.

## Routing: Load Only What Matches

Before drafting or editing, identify language, genre, and goal and load the relevant references (paths relative to `<skill-dir>`, the parent directory containing this `SKILL.md`):
- **English text**: `references/patterns-en.md` and `references/author-voice-profile.md`
- **Chinese text**: `references/patterns-zh.md`
- **Genre rules**: `references/genre-playbooks.md` (`academic`, `report`, `literary`)
- **Style DNA extraction or optional non-academic voice presets**: `references/style-dna.md` (load ONLY when user asks for voice matching, sample Style DNA extraction, or an essay/report voice preset)
- Pair with `academic-originality` whenever similarity/plagiarism risk, paraphrasing, citation auditing, or CNKI/VIP/Turnitin report triage is involved.

## Detection-Before-Edit Audit Workflow (For Existing Drafts)

Here `<skill-dir>` refers to the directory containing this `SKILL.md` (use `python3` on macOS/Linux, `python` on Windows). For `.docx` manuscripts, convert to Markdown first (`pandoc draft.docx -t markdown -o draft.md`); raw LaTeX `.tex` macros are not natively stripped by the auditor.

1. **Run offline scan first (optional — when a local file and Python/shell execution are available; otherwise skip directly to Step 2):**
   - English: `python <skill-dir>/scripts/stylometry_audit.py <file.md> --lang en --profile plain --out before.json` (or `--profile formal`)
   - Chinese: `python <skill-dir>/scripts/stylometry_audit.py <file.md> --lang zh --profile academic --out before.json` (or `--profile general`)
   - Always prefer `--out before.json` over shell redirection `>` so Windows PowerShell never writes UTF-16 BOM files.
2. **Semantic triage:** Check hits against the 4-tier triage (Priority 1 structural tells, Priority 2 register/cohesion clusters, Review-Only human judgment, Protected false-positive guard).
3. **Apply localized surgical edits** (or present a concise audit report before editing when the user asked for a review first), preserving every fact, number, citation scope, authorship cue, and markdown structure.
4. **Final 3-Question Self-Check & Re-Audit:**
   - *(a)* Read aloud mentally—does any sentence still sound like officialese, translationese, defensive disclaimers, chopped bullet prose, or an awkward splice?
   - *(b)* Bidirectional fidelity & attribution—can every fact, number, hedge, term, figure/table label, ownership cue (`our / 本文提出`), and citation scope be traced 100% to the original draft, with neither overclaiming nor silent claim retraction?
   - *(c)* Register & structural discipline—does the Abstract follow a natural Problem → Method → Result arc, are limitations consolidated in their dedicated section, and did the edit avoid both fake staccato and casual dumbing-down?
   - Re-run `stylometry_audit.py <revised.md> --compare before.json` (when local) to confirm structural metrics improved without artificial distortion.

## Long-Document Pipeline (> 800 English Words / > 1,500 Chinese Characters)

For long Markdown documents (do NOT export `.docx`/`.pdf` until the user confirms the `.md` draft):

1. **Stage 1 — Atomic Fact & Argument Outline:** Extract verified facts, exact numbers, and `(Author, Year)` citations into thematic groups (organized by argument, method, or trade-off—NOT paper-by-paper).
2. **Stage 2 — Chunked Thematic Drafting (400–800 words / 600–1,200 Chinese chars per chunk):** Draft or restructure each section from the outline without copying old AI syntax. Enforce thematic synthesis, varied syntactic architecture (no fake staccato), natural repetition of core domain nouns, uneven paragraph depth without tidy wrap-ups, concrete study anchors, and tables for dense parameter grids.
3. **Stage 3 — Offline Structural Audit + Cold Semantic Check:** Run `stylometry_audit.py` and verify seven closed criteria: (a) synonym cycling, (b) adjacent sentence isomorphism / subject-locked chains, (c) zero-jump over-cohesion, (d) stat-cannon compression or low-entropy boilerplate, (e) performative staccato stubs or flat bullet-prose, (f) paragraph-end wrap-ups & causal slides, (g) defensive disclaimers, claim retraction, or limitation bleed.
4. **Stage 4 — Minimal Surgical Fixes & Fidelity Diff:** Fix only flagged spots, re-run `stylometry_audit.py --compare before.json`, and verify 100% citation scope, ownership, and numeric preservation.

## File, Format & Export Protection

- Read the full target file/section before editing.
- Edit prose only; keep code blocks, inline code, commands, file paths, URLs, YAML frontmatter, LaTeX, blockquotes, footnotes, citations, raw data, and tables intact.
- Preserve heading hierarchy and anchors unless asked to restructure; always keep a blank line before `---` horizontal rules so Markdown never turns the preceding paragraph into a setext H2 heading.
- **DOCX/PDF export hygiene:** Only export when the user explicitly asks and confirms the `.md` draft first. If local office/conversion tools (Word, LibreOffice, Pandoc) are available, populate genuine `Author`/`Title` metadata, refresh fields/TOCs, and inspect page breaks; otherwise deliver clean Markdown. **Never fabricate or spoof editing telemetry** (`TotalTime`, fake creation dates, or fake revision histories).

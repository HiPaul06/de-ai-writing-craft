---
name: humanize-prose
description: >-
  Make Chinese and English prose sound naturally human ("说人话"), strip defensive AI hedging
  ("叠甲"), and remove structural AI writing tells across academic papers, technical/business
  reports, literary essays, and Chinese fiction/narrative dialogue while preserving facts,
  citations, epistemic certainty, and author voice—including Chinese academic AIGC pattern fixes,
  narrative/dialogue de-templating, and optional Style DNA extraction. Auto-use when the user asks
  to draft, polish, humanize, unslop, fix defensive writing, extract writing Style DNA, or remove
  AI tone from prose
  (去AI率、去AI味、降AI率、降AIGC、降AI痕迹、反防御性写作、去叠甲、润色、潤色、说人话、說人話、自然改写、自然改寫、作家风格/文风提取、小说去AI味、网文改写、对白润色、叙事自然化).
  Do NOT activate for routine code comments, commit messages, short bug tickets, or pure
  programming Q&A unless the user explicitly asks to polish prose.
license: MIT
---

# Humanize Prose v3.7 (中英双语 · 去 AI 味、反防御性写作、四文体隔离与协同、叙事对白、中文学术专项与 Style DNA)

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

## Non-Negotiable Priority Order & Universal Surgical Kernel (跨文体通用外科内核)

1. **Preserve truth, precision, authorship, and citation scope (`信息守恒`).** Never fabricate facts, numbers, dates, citations, data, mechanisms, plot deals, or first-person experiences. Every substantive claim, hedge, and attribution after editing must trace directly to source facts.
2. **Respect genre, register, and scope.** Academic writing stays disciplined and evidence-bound; technical/business reports stay direct; literary essays keep nuance; fiction/narrative dialogue preserves plot outcomes, timeline, and character agency.
3. **Match real author voice or Style DNA when provided.** A genuine user-written sample (or project-local `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` Style DNA card) overrides generic defaults.
4. **Two Universal Pruning Tests + Anti-Multi-Layer Restatement (删冗双检与反“同义多连证”):**
   - **Deletion Test (删除测试):** Mentally remove a candidate sentence or clause—if factual accuracy, evidence, causal chain, register, rhythm, and discourse continuity remain intact, cut it.
   - **Specificity Test (具体性测试):** Ask what concrete action, mechanism, variable, condition, or consequence an abstract phrase maps to. Replace vague abstraction with the draft's real evidence; if missing, flag the gap instead of inventing details.
   - **Anti-Multi-Layer Restatement (反多连证):** LLMs routinely prove the same point 2–3 times in layered wraps (*Academic/Report:* metric → paraphrased restatement → hollow significance tail; *Narrative/Essay:* action → inner realization → narrator explanation). Keep the single layer that carries the sharpest information or tension.
5. **Strict 4-Stage Surgical Order with Frozen Zones & Seam Read-Through (冻结区四步改稿序与接口连读):**
   - **Step A — Freeze & Lock:** Keep strong, unflagged paragraphs frozen; lock invariant facts, units/denominators (single vs cumulative, individual vs group, % vs percentage points), citations, authorship, timeline/knowledge bounds, and boundary links into adjacent untouched text.
   - **Step B — Fix Hard Logic First:** Repair causal gaps, ambiguous referents/pronouns, unit/baseline mismatches, citation-scope drift, and physically/logically impossible wording *before* touching prose polish.
   - **Step C — Surgical Pattern Cuts:** Apply Deletion/Specificity tests and genre-matched AI fixes—localized surgery on solid drafts, atomic-fact rebuilding only on heavily templated AI drafts.
   - **Step D — Seam & Cadence Read-Through:** Read edited spans *together with the 1–2 untouched sentences immediately before and after them* to verify voice, register, transition, and cadence match seamlessly—restoring any connective particle or pause whose removal broke flow.

## Language, Script & Register Defaults

- **Mirror the user's Chinese script:** Keep **Simplified Chinese (`简体中文`, `“”`)** when the input or target file is Simplified; keep **Traditional Chinese (`繁體中文`, `「」`/`『』`, consistent HK or TW terminology)** when the input or target file is Traditional. Only convert between Simplified and Traditional when the user asks.
- **English register default (`plain`):** Use clear, everyday B1–B2 academic English with exact domain terminology and crisp scholarly verbs—avoiding obscure C2/GRE show-off words. Switch to `formal` register when the user requests journal-level C1–C2 prose or supplies a formal native writing sample.
- **Chinese academic register (`academic`):** Keep rigorous scholarly Chinese while breaking rigid templates via topic-fronting, conditional framing, concrete study anchors, and natural voice variation—never casual slang.
- **Chinese narrative / fiction register (`narrative`):** Keep natural scene perspective, plain functional verbs (`说`/`问` are healthy), and task-driven rhythm without importing academic formality or penalizing crisp dialogue exchanges.

## Routing: Load Only What Matches (四文体隔离与协同矩阵)

Before drafting or editing, identify language, genre (`academic`, `report`, `literary`, or `narrative`), and goal, and load **only** the matching references (paths relative to `<skill-dir>`, the parent directory containing this `SKILL.md`):

| Genre / Task | Load These References | Contamination Firewall (Do NOT Load / Apply) |
|---|---|---|
| **`academic`** (EN/ZH papers, theses, lit reviews) | `patterns-en.md` + `author-voice-profile.md` (EN) or `patterns-zh.md` (ZH); `genre-playbooks.md` §1; pair `academic-originality` for similarity/citations | **NEVER** load `narrative-dialogue.md` or literary presets in `style-dna.md` |
| **`report`** (work updates, tech docs, RFCs, business memos) | `patterns-en.md` or `patterns-zh.md`; `genre-playbooks.md` §2 | **NEVER** load fiction POV / micro-action rules (rely on Universal Surgical Kernel + BLUF) |
| **`literary`** (essays, columns, reviews, feature profiles / 人物特写与纪实非虚构) | `patterns-en.md` or `patterns-zh.md`; `genre-playbooks.md` §3; **selectively** load `narrative-dialogue.md` ONLY when scenes or dialogue appear (strict non-fiction factuality: zero invented quotes/memories) | **NEVER** apply academic boilerplate rules or invent personal anecdotes |
| **`narrative`** (fiction, novels / 网文, short stories, scripts, character dialogue) | `patterns-zh.md` (or `patterns-en.md`); `genre-playbooks.md` §4; **full `narrative-dialogue.md`** | **NEVER** apply academic register/citation rules or treat short dialogue turns as fake staccato |
| **Style DNA / Voice Presets** | `style-dna.md` (ONLY when user asks for voice matching, sample Style DNA extraction, or an optional non-academic preset) | Never copy another topic's macro-skeleton; never apply literary presets to academic papers |

## Detection-Before-Edit Audit Workflow (For Existing Drafts)

Here `<skill-dir>` refers to the directory containing this `SKILL.md` (use `python3` on macOS/Linux, `python` on Windows). For `.docx` manuscripts, convert to Markdown first (`pandoc draft.docx -t markdown -o draft.md`); raw LaTeX `.tex` macros are not natively stripped by the auditor. Supports UTF-8, UTF-16/32 BOM, GB18030 `.txt`, auto single-newline `.txt` paragraphs, and multi-file/directory batch scanning.

1. **Run offline scan first (optional — when local file(s) and Python/shell execution are available; otherwise skip directly to Step 2):**
   - English: `python <skill-dir>/scripts/stylometry_audit.py <file.md> --lang en --profile plain --out before.json` (or `--profile formal`)
   - Chinese Academic / General: `python <skill-dir>/scripts/stylometry_audit.py <file.md> --lang zh --profile academic --out before.json` (or `--profile general`)
   - Chinese Narrative / Fiction / Dialogue: `python <skill-dir>/scripts/stylometry_audit.py <chapter.txt> --lang zh --profile narrative --out before.json`
   - Always prefer `--out before.json` over shell redirection `>` so Windows PowerShell never writes UTF-16 BOM files.
2. **Semantic triage:** Check hits against the 4-tier triage (Priority 1 structural tells, Priority 2 register/cohesion clusters, Review-Only human judgment, Protected false-positive guard).
3. **Apply the 4-Stage Surgical Order (Freeze → Hard Logic/Units/Referents → Surgical Pattern & Deletion/Specificity Cuts → Seam Read-Through)**—or present a concise audit report before editing when the user asked for a review first—preserving every invariant fact, number, citation scope, authorship cue, plot outcome, and markdown structure.
4. **Final 3-Question Self-Check & Re-Audit:**
   - *(a)* Read edited spans **with their untouched before/after neighbor sentences**—does any sentence still sound like officialese, translationese, defensive disclaimers, redundant action/mental restatement, chopped bullet prose, or an awkward splice?
   - *(b)* Bidirectional fidelity & attribution—can every fact, number, unit/denominator, hedge, term, figure/table label, ownership cue (`our / 本文提出`), citation scope, and character/plot state be traced 100% to the original draft, with neither overclaiming nor silent claim retraction?
   - *(c)* Genre & structural discipline—does the Abstract follow a natural Problem → Method → Result arc with limitations consolidated (academic), does the report stay BLUF (report), or do perspective/dialogue/pacing hold cleanly (narrative), avoiding both fake staccato and casual dumbing-down?
   - Re-run `stylometry_audit.py <revised.md> --compare before.json` (when auditing a single local file) to confirm structural metrics improved without artificial distortion.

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

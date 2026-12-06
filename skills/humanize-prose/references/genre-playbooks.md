# Genre Playbooks (学术 · 普通报告 · 文学随笔 · 叙事小说与对白)

"说人话" / sounding human depends on who is reading and why. Apply the matching playbook below before drafting or rewriting—and keep strict boundaries between genres so one craft's rules never pollute another.

---

## 1. Academic Papers & Reports (`academic` — 中文论文 / 英文学术报告)

### Core Standard
Clear, restrained, specific, and evidence-driven. **Never trade precision or scholarly register for smoothness.** Every paragraph should advance an argument, method decision, or critical comparison rather than reciting textbook background.

> **Style Boundary:** Never apply literary writer presets from `style-dna.md` to academic papers. If the user wants closer alignment to a target journal or their own prior academic voice, extract an **Academic Style DNA** card from 2–3 human scholarly exemplars instead.

### Breaking the "AI Academic Survey" Feel (English & General)
Even with zero buzzwords, LLM-drafted research reports feel synthetic when they read like compressed database summaries rather than an author working through real research decisions:
- **Narrate decisions, not abstract summaries:** State why a finding mattered, what surprised you, or what constraint forced a trade-off (`Inspecting the vendor's API documentation overturned an early assumption: the service does support batch exports, but only under enterprise rate limits.`).
- **Keep tables for dense specs, prose for reasoning:** If a table or appendix already lists full hardware specs, latencies, sample breakdowns, or confidence intervals, do not stuff 8+ bracketed tuples into a single paragraph. Weave only decision-driving numbers into reasoning clauses and point readers to the table for the full grid.
- **Calibrate vocabulary & register to the real author (avoid "journal-editor over-polish"):** Under the default `plain` register, keep technical terms accurate (`F1 score`, `p-value`, `latency`, `regression`), while preferring everyday B1–B2 verbs and nouns over obscure C2/GRE words (`marginally`, `solely`, `wholly`, `equate`, `diverge`, `erode`). Use plain `but` naturally rather than stacking `while`/`whereas`/`yet`, keep most sentences around 14–26 words (avoid 38+ word walls), skip mid-paragraph bolding inside abstracts or academic prose, avoid chaining fronted `-ing` gerund openers (cap ≤3 per 3,000 words), and do not open 3+ consecutive survey paragraphs with detached abstract thesis sentences. Switch to `formal` register when the user requests journal-level prose.
- **Spelling neutrality:** Follow the spelling convention of the draft unless the user asks for strict UK or US spelling.
- **Vary syntactic architecture, not fake staccato:** Combine thematic multi-source synthesis, subordinate conditions, embedded caveats, and uneven paragraph depth. Do **not** chop natural explanations into clipped 4–7 word stubs (`"X is out. Y is out too."`), do **not** cycle synonyms for the same domain noun, and do **not** close every paragraph with a tidy wrap-up takeaway (`"These findings justify..."`, `"That gap supports..."`).
- **Draft from atomic facts on AI templates; localize edits on human drafts:** When fixing AI-templated paragraphs, rebuild sentence order and clause structure from atomic facts while keeping every number, citation, unit, and attribution intact. When polishing an existing mostly human draft, apply localized surgical fixes rather than rewriting the whole paragraph from scratch.

### Chinese Academic Papers (`中文论文专项` — 兼顾学术严谨与降 AI 痕迹)
Chinese academic papers (theses, CSSCI/CSCD journals, CNKI/VIP/Wanfang review) have distinct synthetic patterns that differ from casual blogs:
- **Break 3-step causal slides, boilerplate shells & cloned CS/STEM abstract templates:** Cut `通过……，从而……，进而……` chains and abstract shells (`呈现出……态势`, `有机统一/深度融合`, `提供了有力支撑/理论依据`, `具有极其深远的意义`, `亟待进一步完善`). Also break the **post-buzzword default template** (`为此，本文提出一种……，引入……以降低……` followed immediately by `在 X 数据集上的实验结果显示，该方案将……`) by naturally varying how the bottleneck leads into the design and result, while preserving `本文提出` ownership and rigorous scholarly register.
- **Check causal validity on caveats & distinguish standalone paragraphs from full papers:** Never join unrelated limitations with a false `由于/受限于` causal bridge (e.g., a small image count does not *cause* untested cross-hardware generalization—state each boundary accurately on its own terms). When revising a **full multi-section paper**, move extended scope caveats cleanly to `Limitations / 局限性`; when revising a **standalone abstract or single paragraph** with no separate `局限性` section present, keep one crisp, neutral, non-apologetic boundary clause in-text so the paragraph does not accidentally overclaim when pasted on its own (and optionally add a 1-line note if it belongs to a full manuscript).
- **Rotate subject position without losing scholarly tone:** Avoid locking the core term or `本文 / 本研究 / 该模型` into the subject slot of 4 consecutive sentences. Shift naturally between conditional/context openers (`在……条件下`), table/data subjects (`表 2 的对比结果表明`), process clauses (`预处理阶段先剔除……再执行……`), and concise active statements.
- **Synthesize Chinese literature by debate, not roll-call:** Replace `张明（2022）研究了……；李华（2023）认为……；综上所述……` with thematic synthesis grouping 2–3 studies around a shared mechanism, contradiction, or boundary condition.
- **Flag low-entropy textbook paragraphs instead of hallucinating:** If an Introduction or Discussion paragraph lacks concrete anchors (dataset scope, parameter condition, empirical contrast, or figure reference), flag `[建议补充本研究具体条件/实证锚点]` rather than inventing details—and **never** inject casual slang (`说白了`/`我觉得`) or stacked weak hedges (`似乎在某种程度上粗略观察`).
- **Avoid full-paragraph re-rewrite rebound:** For flagged sections of an existing thesis, preserve 30–50% of solid original human phrasing and refactor only the rigid clauses, then audit with `stylometry_audit.py --lang zh --profile academic`.

### Section Risk Tiers (Process Long Papers Section-by-Section)
- **Lower-risk prose (safe to restructure sentences & tighten paragraphs):** Abstract, Introduction framing, Literature synthesis prose, Discussion, Conclusion.
  - Primary targets: grand openings ("In today's rapidly evolving...", "随着……的发展"), empty significance claims, stacked signposts (`Moreover/Furthermore`, `值得注意的是`), generic outlook endings.
- **High-risk prose (default to minimal surface edits only — keep technical skeleton intact):** Methods, Experimental Setup, Equations/Notation, Statistical/Numerical Results, Multi-source attribution comparisons in Related Work.
  - Never alter numbers, units, p-values, confidence intervals, dataset names, algorithm names, variable symbols, or who claimed what.
  - If a high-risk sentence feels slightly stiff but rewriting risks shifting technical meaning or attribution, **leave it intact** and note it briefly outside the text if helpful.

### Claim Strength, Epistemic Discipline & Anti-Defensive Writing
- Default stance: **Calibrated Assertiveness** (match the exact strength supported by evidence—neither overclaiming nor timidly retracting solid findings).
- Check epistemic verbs carefully:
  - Observational/preliminary evidence → `suggests`, `is consistent with`, `表明可能`, `提示`
  - Controlled/tested evidence → `shows`, `reduces`, `improves by X%`, `结果显示`
- **Anti-Defensive Writing (4 Pillars — EN & ZH):**
  1. **Claim-forward without inverting structure:** Cut throat-clearing and self-deprecating apologies (`While limited to...`, `尽管本研究存在诸多不足……`), while preserving a natural Abstract arc (*Problem → Our proposed method/system → Measured results*) and keeping explicit authorship (`our / 本文提出`).
  2. **Positive scope delimitation:** State concrete test conditions (`Under X, method Y reduces error by 12%`) rather than negative disclaimers (`does not claim to solve A, nor intend to replace B`, `本文并非试图……`).
  3. **Structural separation:** Keep genuine methodological limits consolidated and candid inside a dedicated `Limitations / Threats to Validity / 局限性` section instead of repeating `further research is needed / 仍有待进一步验证` across every section.
  4. **Anti-retraction:** Never downgrade a verified result into timid fluff (`may potentially help to some extent`, `在某种程度上似乎有助于`). Keep **one** honest hedge when uncertainty is real; cut stacked double-hedges and empty intensifiers (`remarkably`, `profoundly`, `极大地`, `显著地` without statistical tests).

### Discipline & Language Norms
- **CS / Engineering / Data Science:** Direct, concise, active voice (`We evaluate...`, `本文比较了……`) is natural; concrete method names and metrics beat abstract adjectives.
- **Biomedical / Natural Sciences:** Active or passive in Methods as conventional; pair claims with sample sizes, intervals, or test conditions.
- **Social Sciences / Humanities:** Match the discourse architecture to the actual prompt and venue—**never** force a single regional or sub-genre aesthetic (such as Hong Kong semi-classical prose or combative polemics) onto all Chinese or English social science/humanities writing:
  - *Prompt-focus supremacy:* When a prompt explicitly asks to **compare or evaluate rival schools**, let cases and premises actively engage each other rather than writing isolated parallel summaries. When a prompt asks to **positively expound a theme through separate examples** (e.g., `论 X——以 A、B 为例`) or run a **neutral empirical analysis**, let each case or empirical factor unfold clearly on its own terms without inventing straw-rival theories or forcing an artificial A-vs-B showdown.
  - *Depth & source discipline:* Prioritize analytical dwell-time on core texts, archival records, or datasets over high-density single-sentence footnote parades; engage named scholars' reasoning substantively rather than hanging silent ornamental citations on textbook truisms; preserve sharp primary wording; avoid robotic takeaway closers (`这清楚说明……`) and all-harmony broadcast endings on every paragraph; skip patronizing layperson glosses (`，意思是……`) when addressing instructors or domain peers (while keeping normal concept definitions intact when introducing unfamiliar technical or policy terms).
- **Spelling & Terminology:** Follow the user's preferred spelling convention and never distort standard domain terms just to vary wording.

### Integrity & Discourse Guardrails
- Never invent citations, sample sizes, metrics, or literature claims to make a vague paragraph look specific. If a paragraph contains an unattributed claim (`Many studies show...` / `研究表明……`), **never silently delete the attribution to turn it into a naked fact**—keep the attribution intact and flag `[需要核实出处 / citation needed]` outside the text unless the user explicitly authorizes removing the claim.
- **Middle-body & discourse check (Introduction / Literature Review / Discussion):** Audit the middle third hardest where LLM prose tends to sag into predictable consequence-and-summary filler. Check whether adjacent paragraphs include genuine comparison, boundary testing, or counter-evidence rather than repeating *statement → consequence → takeaway* (keep Methods/Results scannably structured as normal).

### Long-Document Pipeline (> 800 English Words / > 1,500 Chinese Characters) & Export Hygiene
For long Markdown manuscripts (do NOT export `.docx`/`.pdf` until the user confirms the `.md` draft):
1. **Stage 1 — Atomic Fact & Argument Outline:** Extract verified facts, exact numbers, and `(Author, Year)` citations into thematic groups (by argument, method, or trade-off—NOT paper-by-paper). Verify Material Sufficiency if drafting non-fiction from scratch.
2. **Stage 2 — Chunked Thematic Drafting (400–800 words / 600–1,200 Chinese chars per chunk):** Draft or restructure each section from the outline without copying old AI syntax. Enforce thematic synthesis, varied syntactic architecture (no fake staccato), natural repetition of core domain nouns, uneven paragraph depth without tidy wrap-ups, concrete study anchors, middle-body vitality, and tables for dense parameter grids.
3. **Stage 3 — Structural & Cold Semantic Audit:** Run `stylometry_audit.py` (when local CLI tools exist) and verify seven closed criteria: (a) synonym cycling, (b) adjacent sentence isomorphism / subject-locked chains, (c) zero-jump over-cohesion & discourse outline monotony, (d) stat-cannon compression or low-entropy boilerplate, (e) performative staccato stubs or flat bullet-prose, (f) paragraph-end wrap-ups & causal slides, (g) defensive disclaimers, claim retraction, false causal caveats, or limitation bleed.
4. **Stage 4 — Minimal Surgical Fixes & Fidelity Diff:** Fix only flagged spots, re-run `stylometry_audit.py --compare before.json` (if available), and verify 100% citation scope, ownership, and numeric preservation.
- **DOCX/PDF export hygiene:** Export only after the user confirms the `.md` draft. Populate genuine `Author`/`Title` metadata, refresh fields/TOCs, and inspect page breaks when local tools are available; **never fabricate or spoof editing telemetry** (`TotalTime`, fake creation dates, or fake revision histories).

---

## 2. General, Technical & Business Reports (`report` — 工作报告 / 项目进度 / 技术文档 / 商业分析)

### Core Standard
**Bottom line up front (BLUF)**, reader-respecting, concrete, zero fluff. A busy reader should get the decision, status, or finding immediately without wading through throat-clearing.

### Key Moves
- **Write like the practitioner, not a buzzword-erased press release:** When humanizing engineering notes, postmortems, or technical memos, rebuild stiff PR phrasing (`Our latest X makes... The new pipeline uses... Beyond latency, ...`) into how a real engineer talks to peers (`We moved X off Y because...`)—using concrete active verbs (`cut`, `swap`, `ship`) rather than stiff changelog shells (`perform`, `supports`), while keeping **every explicit commitment (`zero downtime`), metric, and `[citation needed]` attribution caveat** intact.
- **Lead with the point:** Cut throat-clearing intros and background the reader already knows (especially in progress updates, meeting briefs, and status reports). If the prompt asks only to explain *why* something went wrong, stop once the root cause lands—do not append an unsolicited 1-2-3 checklist unless action items were requested.
- **Replace buzzwords with actions:** Turn `赋能/抓手/闭环/全面提升` or `leverage/holistic/seamless/streamline` into what actually happens, who owns it, and what changed.
- **Respect status boundaries & cut teflon disclaimers:** Keep `completed`, `in progress`, `blocked`, and `planned` (`已完成 / 进行中 / 受阻 / 计划中`) completely sharp—never blur planned work into achieved results. Replace defensive CYA filler (`仅供参考`, `视实际情况而定`, `to some extent`, `where applicable`) with explicit prerequisites, metric cutoffs, and risk owners.
- **Clean structure without decorative clutter:**
  - Use bullets or tables when readers compare options, track milestones, or scan specs.
  - Convert padded `- **Label:** Label does X...` lists into direct prose or tighter bullets without redundant labels.
  - Strip decorative emojis, clickbait headings, and empty motivational closers.
- **Preserve technical artifacts & procedural clarity (for runbooks, API guides & technical procedures):**
  - Keep commands, version numbers, API names, parameters, file paths, and dates exact. Never repeat a heading verbatim in the opening sentence (`## Latency` → skip `Latency matters.`).
  - **Condition before command:** Put the triggering condition first (`If the migration fails, inspect logs/migrate.log` / `若迁移失败，先查 logs/migrate.log`), never bury a critical condition after an irreversible step.
  - **Warning = action/condition first, risk immediately after:** (`Do not run this against production. The command drops existing tables.` / `切勿在生产环境执行：该命令会清空现有表。`)
  - **Name exact prerequisites before the step that needs them:** Identify the host, service, flag, or prior state explicitly (`Restart the sync worker on the job host` rather than vague `Restart the service`).
  - *(Do NOT import strict aerospace word caps or ban normal modals like `may/should` into general reports or academic writing.)*
- **Optional voice preset:** Only the `first-principles-essay` preset in `style-dna.md` fits technical memos/engineering narratives; avoid literary presets in business/status reports.

---

## 3. Literary, Essays, Reviews & Narrative Nonfiction (`literary` — 文学随笔 / 书评影评 / 观点文章 / 人物特写与纪实非虚构)

### Core Standard
**Specificity over abstraction, restraint over melodrama, showing over lecturing.** Good human essays and narrative nonfiction trust the reader instead of underlining the moral after every scene.

### Anti-AI Traps Specific to Literary & Essay Prose
- **Break the diplomatic 4-beat essay template & unsolicited prescriptions:** Avoid the default LLM essay arc (*concession "I love X too, yet I understand..." → 3 safe balanced reasons → caveat packed with stock literary metaphors → warm tolerant sigh*). Commit to one concrete speaker perspective (never hedge narrator identity like `上了一天班或课`), spend uneven space on what actually drives the observation, avoid cloned mirror couplets (`X 的人少了，Y 的人更少`) and filler rhetorical questions (`谁还会……？`), and **stop when the point finishes landing**—never tack on unsolicited 1-2-3 advice.
- **Cut stock "poetic AI" imagery:** Overused atmospheric clichés (`tapestries of light`, `echoes of`, `symphony of`, `silent witness`; 中文里的 `光影交错`, `泛起涟漪`, `齿轮/青苔/霓虹` 万能意象, 堆砌四字抒情词, 以及评论文里泛滥的抽象美学套话). Keep concrete, grounded details from the original or lived observation.
- **Cut post-scene lecturing & redundant multi-layer restatement:** After an image, dialogue, or anecdote, stop—do not append a sentence explaining what it symbolizes (`This moment reminded me that...`, `这一刻我明白了，原来……`).
- **Break symmetrical cadence:** Avoid paragraph after paragraph of balanced antitheses, tricolons, or aphoristic punchlines. Let sentences breathe unevenly—a meandering reflection followed by a plain short observation, or ending a paragraph quietly without a grand summary.
- **Preserve authentic tension & voice:** Keep genuine hesitation, mixed feelings, dry humor, contradiction, or understatement. Never smooth an honest opinion into "both sides have merit" (`各有利弊/见仁见智`).
- **Human-draft preservation & anti-fake-authenticity (真人初稿保手迹 + 拒绝“伪真实戏服”):**
  - When polishing a user's **own** essay or column (Track A), treat plain linear statements, modest roughness, the author's chosen abstraction level, and natural Chinese modal particles (`呢/吧/啊/嘛`) as handwriting—not defects to polish away. Never manufacture symmetrical aphorisms ("不写金句"), and self-audit **only the spans you changed**.
  - Never cosplay "human grit" by sprinkling fake internet slang (`老铁/谢邀/讲真`) or invented atmospheric props (`凌晨三点的屏幕/冷掉的咖啡/窗外下着雨`) into non-fiction. Real human presence comes from concrete material provenance (what happened, what surprised you, what evidence shifted your view, what remains unsettled).
- **Discourse flow & first-sentence outline check:** Read only the first sentence of each paragraph in order—if they form a sterile administrative outline (*background → cause → effect → moral*), break the lockstep sequence, vary paragraph texture across the middle third, and let at least one paragraph compare, question, or complicate an earlier assumption.
- **Selective narrative synergy (人物特写 / 纪实非虚构 / 场景化随笔):** When a nonfiction essay or feature profile includes live scenes or real interview quotes, selectively load `references/narrative-dialogue.md` **Parts 1–2** for scene restraint, speaker anchoring, and cutting decorative micro-actions—while enforcing **strict non-fiction factuality** (never load Part 0 fiction plot invention).
- **Optional Style DNA & presets:** Load `references/style-dna.md` if the user wants to extract their own writing Style DNA from 2–5 past essays or opt into one of the four de-caricatured presets (`plainspoken-observational`, `lucid-skeptical`, `austere-incisive`, `first-principles-essay`).
- **Strict non-fiction fact boundary & Material Sufficiency Gate:** In non-fiction essays, feature profiles, book/film reviews, or personal reflections, NEVER invent personal anecdotes, childhood memories, unrecorded quotes, or fake sensory experiences. When drafting a long-form non-fiction piece from scratch (`>= 800 words` / `>= 1,200 Chinese chars`) from sparse bullets, verify materials first—research public facts or ask up to 3 focused questions; if told to write directly with thin material, deliver a tighter, shorter real draft instead of padding.

---

## 4. Fiction, Novels, Scripts & Character Dialogue (`narrative` — 小说 / 网文 / 故事 / 剧本 / 对白)

> **Module Routing:** Always pair this section with `references/narrative-dialogue.md` (and `stylometry_audit.py --lang zh --profile narrative` when auditing locally). Load **Part 0 (Macro Story Skeleton)** ONLY when drafting new fiction or explicitly authorized to restructure plot/endings; for prose/dialogue-only polish on an existing draft, freeze plot invariants and apply **Parts 1–2** only. **Never** apply academic paper rules, citation-density checks, or short-dialogue staccato penalties here.

### Core Standard
**Clear perspective, honest cause-and-effect, pressure-driven turns, and task-driven rhythm.** Let readers immediately see who is acting, what they want, what constrains them, and what actually changed—without the narrator hovering overhead explaining every beat.

### Key Moves
- **Lock plot invariants first:** Before revising style, freeze plot outcomes, character choices, relationship stages, timeline order, quantitative baselines, and what each character knows vs does not know. Never smuggle in unauthorized secrets or new plot deals when asked only to polish prose/dialogue.
- **Filter scenes through bounded POV:** Show what matters to the viewpoint character's current goal and pressure instead of running an omniscient room-and-risk inventory.
- **Cut triple restatement & reflexive micro-action stamps:** Do not pair a clear action with an explicit mental restatement (`他知道/明白/意识到……`) and a narrator verdict; strip mechanical micro-actions (`抿嘴`/`喉结滚动`/`指尖蜷起`/`缓缓移开视线`) appended to ordinary exchanges, and trust plain `说`/`问`.
- **Keep dialogue anchored and reactive:** Clarify the contested object, units/baselines, and speaker anchors first; make each reply answer the active pressure (pushback, bargain, dodge, interruption, or action) rather than reciting textbook exposition.
- **Match paragraph rhythm to narrative task:** Break both monotonous *observe → explain → summarize* blocks and long cascades of `<=20`-char one-line narration paragraphs—while keeping snappy short dialogue exchanges untouched.
- **Verify physical logic & seam continuity:** Confirm every physical action works on a mental camera (grip, distance, prop ownership) and read revised passages together with untouched before/after paragraphs.

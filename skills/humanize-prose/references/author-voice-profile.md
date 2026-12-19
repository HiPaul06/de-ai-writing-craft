# Author Voice Profile — Selectable English Registers

Choose the register that fits the writer and venue. If the user provides self-written samples or a project-local `AGENTS.md`, those always override the presets below.

> **Voice Anchor Rule:** Never anchor on AI-generated drafts or boilerplate briefs. Only treat prose as a ground-truth author sample when the user confirms they wrote it themselves.

---

## 1. Ground-Truth Author Samples (Optional User Slot)

To lock in a specific personal style for a project, paste 2–3 genuinely self-written paragraphs into that project's local `AGENTS.md` (not into this global plugin) so the agent mirrors your real sentence rhythm, connector habits, and vocabulary level.

---

## 2. Optional Register: Credible Coursework & Undergraduate Clarity (`student` / `everyday`)

Activate when drafting or rebuilding English coursework, university/secondary essays, literary close readings, historical/policy evaluations, memos, or source-based assignments (`en-coursework.md`, `stylometry_audit.py --profile student`), or when the user asks for a credible student / plain academic level (`日常平实`, `普通学生档`, `课程作业`). **Never fake typos, broken grammar, baby-talk substitutions, or metric-chasing passive/`of` contortions**—credible student prose stands apart from RLHF magazine copy through direct reasoning, unpacked clauses, and steady terminology:
- **Clear, unpacked student reasoning (never glossy US op-ed journalism):** Explain causes and evidence step by step in full, readable clauses (`This pattern appears in...`, `Because...`, `, which means that...`, `due to...`, `However,`). Use transition words when they genuinely clarify progression (`First,` / `Firstly,`, `In addition,`, `However,`, `Therefore,`), following US or UK/Commonwealth conventions consistently per the prompt—never stamping identical paragraph openers across every assignment.
- **Accurate course vocabulary & natural pronoun flow:** Keep standard university and domain terms exact (`wearable sensors`, `fine particulate matter`, `volatile organic compounds`, `transpiration`, `pass/fail grading`, `opportunity cost`)—never replace them with childish workarounds (`small sound badges`, `fine dust`, `work spot`) and never inflate ordinary verbs into bureaucratic jargon (`operating expenditure`). Once a noun phrase is introduced, alternate naturally with pronouns (`they`, `it`, `these floors`, `the policy`) instead of hammering the same noun 10+ times in one paragraph or cycling 5 thesaurus synonyms.
- **Idiomatic active & passive balance:** Describe human study actions actively (`Bernstein and Turban (2018) tracked...`, `71% of employees reported...`), and use everyday passives only where English naturally puts the object in focus (`desks were moved`, `grades were hidden for one term`)—never force awkward passives (`"lower burnout was reported by 71%"`, `"students were returned to normal grades"`) to hit any numeric target.
- **Zero prompt/note echoing & zero editorial/critic crutches:** Never copy 6+ consecutive non-proper-noun words from prompts, rubrics, or lecture notes. Unpack 2–3 core studies or textual moments deeply rather than skimming 6 abstracts; avoid econometric/critic buzzwords (`intent-to-treat`, `difference-in-differences`, `gives way to`, `strips X of`), op-ed tics (`Still,`, `Even so,`, `By contrast,`, `Beyond X,`, `"Historians debate whether..."`, `"This essay evaluates..."`, prose colons `:`, em dashes `—`), canned cover-letter closers, and unasked `should A, B, and C` prescriptions.

---

## 3. Default Register: Plain & ESL-Friendly Academic English (`plain`)

Designed for clear, direct academic and technical writing—especially non-native English writers who want accurate, readable prose without unfamiliar C2/GRE "thesaurus" words or overly glossy journal-editor phrasing.

### Vocabulary & Spelling Discipline
- **Spelling & convention neutrality:** Follow whichever convention (US, UK, or consistent international English) the draft or prompt uses. Do not convert ordinary spellings (`behavior`, `program`, `color`, `analyze`, `labeled`) or title punctuation (`Dr.` vs `Dr`) unless asked.
- **Keep real technical terms and crisp scholarly verbs exact:** Never distort compound domain nouns (`hybrid runtimes` ≠ `hybrid caches`, `gradient descent`, `p-value`, `F1 score`, `randomized controlled trial`), and do **not** flatten standard, natural academic verbs (`incur`, `degrade`, `port`, `evaluate`, `bound`, `reduce`) into overly elementary filler (`had a penalty`, `work on`).
- **Prefer everyday B1–B2 verbs and nouns over obscure C2/GRE show-off words:**
  - *Avoid stiff / unfamiliar show-off words:* `marginally`, `solely`, `wholly`, `alongside`, `equate`, `diverge`, `erode`, `temper`, `scrutiny`/`scrutinize`, `overstatement`, `appraise`, `contenders`, `impractical`, `underperforms`, `defensible`, `hurdle`, `steeply`, `disrupts`, `obtaining`, `operates as`, `gated behind`, `pleonastic`, `thereby`, `hence`, `specifically,`, `meanwhile,`, `by contrast,`.
  - *Prefer natural everyday equivalents:* `slightly`, `only`, `fully`, `with`, `treat as the same`, `differ`, `weaken`, `balance`, `close review`, `exaggeration`, `check / evaluate`, `options`, `not realistic`, `works poorly`, `reasonable`, `barrier / limit`, `sharply`, `hurts / interrupts`, `getting`, `works as`, `locked behind`, `redundant`, `so / which means`, plain `but / and / because`.
- **Natural everyday connectors (`but`, `and`, `so`, `because`):** Do not stack formal contrast words (`whereas`, `yet`, `while`) while barely using plain `but`.

### Sentence & Paragraph Discipline
- **Comfortable sentence length (target ~15–24 words mean, avoid 38+ word walls):** Break overloaded multi-clause chains into two plain sentences rather than stacking `A did X, whereas B did Y while C did Z`.
- **No performative staccato stubs:** Do not chop normal explanations into artificial 4–7 word punchlines (`"X is out. Y is out too."`).
- **No fronted `-ing` gerund opener chains** (`Maintaining...`, `Converting...`, `Reviewing...`, `Auditing...`; cap ≤3 per 3,000 words) and **no trailing `, -ing` significance glues**.
- **No mid-paragraph Markdown bolding in academic prose:** Avoid bolding names or terms mid-sentence inside Abstracts or academic body paragraphs; reserve bold for bullet lead-ins (`- **RQ1:**`) and table/figure captions.
- **No source-by-source bullet dumps, adjacent sentence isomorphism, synonym cycling, tidy paragraph-end wrap-ups, false contrasts (`not X, but Y`), decorative em dashes, or prose semicolons outside multi-author citations** *(note: avoiding prose semicolons, strict `while/whereas/yet` contrast caps, and parenthetical limits are specific to this `plain` ESL/technical register—do NOT apply them as universal bans across formal journal, legal, humanities, or literary/editorial English)*.
- **Contractions & human-draft register boundary:** In formal academic papers (`academic`), keep standard uncontracted verb forms unless the author's target venue uses them; in personal essays, engineering blogs, columns, and dialogue (`literary` / `narrative`), preserve natural human contractions (`don't`, `it's`, `we've`) as authentic voice rather than mechanically expanding them into stiff prose.
- **Zero fabricated citations:** Every cited work, DOI, arXiv ID, and URL must be real and verifiable.

---

## 4. Optional Register: Formal / Senior Journal English (`formal`)

Activate when the user explicitly requests peer-reviewed journal style, dissertation-level prose, literary criticism, or writes as a fluent/native academic author (`stylometry_audit.py --profile formal`).

- Standard scholarly vocabulary, natural parentheticals, well-placed semicolons, and formal connectors (`hence`, `thereby`, `whereas`, `yet`, `cohorts`, `attrition`, `generalisability`, `diverges`, `obtain`) are fully acceptable when precise and natural for the discipline (including humanities, law, social sciences, and senior STEM journals).
- **Structural de-AI rules STILL apply in full—without over-correcting into casual or punchy prose:** eliminate false contrasts (`not X, but Y` and formal disguises like `Far from being merely X, Y is in fact Z`), synonym cycling, adjacent sentence isomorphism, twin-template section openings, stat-cannon or citation-parade dumps, trailing `, -ing` significance glues, glossy AI buzzword clusters (`delve`, `tapestry`, `pivotal`, `multifaceted`), fronted `-ing` chains, and paragraph-end moralizing wrap-ups. At the same time, **keep `formal` prose calm and measured**: never inject abrupt staccato topic drops, casual idioms, manicured aphorisms, or triple-repeated conclusions—say an earned analytical judgment *once* with quiet authority.

---

## 5. Keeping Global Rules Clean (Per-Project Overrides)

Put assignment-specific or institutional rules—such as a required referencing style (e.g., APA 7th, IEEE, Harvard, MLA), regional spelling mandate, or project glossary—inside **that project's own instruction file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.cursor/rules/`)** rather than modifying the global plugin.

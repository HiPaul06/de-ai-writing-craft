# Author Voice Profile — Selectable English Registers

Choose the register that fits the writer and venue. If the user provides self-written samples or a project-local `AGENTS.md`, those always override the presets below.

> **Voice Anchor Rule:** Never anchor on AI-generated drafts or boilerplate briefs. Only treat prose as a ground-truth author sample when the user confirms they wrote it themselves.

---

## 1. Ground-Truth Author Samples (Optional User Slot)

To lock in a specific personal style for a project, paste 2–3 genuinely self-written paragraphs into that project's local `AGENTS.md` (not into this global plugin) so the agent mirrors your real sentence rhythm, connector habits, and vocabulary level.

---

## 2. Optional Register: Everyday / Modest Student Clarity (`everyday`)

Activate when the user asks for an ordinary, approachable, non-native / undergraduate-realistic level (`日常平实`, `普通学生档`, `别写得太像教授或母语大师`). **Never fake typos or broken grammar**—real modest human clarity comes from structure and word choice, not artificial errors:
- **Linear single-layer clauses:** Subject → everyday verb → plain `because` / `so` / `when` / `but` clause, avoiding nested appositives, fronted participial chains, or rhetorical inversions.
- **Ordinary high-frequency verbs & honest noun repetition:** Use plain verbs (`helps`, `leads to`, `fixes`, `shows`, `treats`, `makes it easier`) and repeat core topic nouns directly instead of hunting for synonyms.
- **Direct transitions & straightforward endings:** Simple links (`First,`, `However,`, `For example,`, `Also,`) are fine when logical; end plainly once the point is made, with zero literary gloss or C2/GRE flexing.

---

## 3. Default Register: Plain & ESL-Friendly Academic English (`plain`)

Designed for clear, direct academic and technical writing—especially non-native English writers who want accurate, readable prose without unfamiliar C2/GRE "thesaurus" words or overly glossy journal-editor phrasing.

### Vocabulary & Spelling Discipline
- **Spelling neutrality:** Follow whichever convention (US, UK, or consistent international English) the draft already uses. Do not convert ordinary spellings (`behavior`, `program`, `color`, `analyze`, `labeled`) into strict UK/US variants unless asked.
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

Put assignment-specific or institutional rules—such as a required referencing style (e.g., APA 7th, IEEE, Harvard), regional spelling mandate, or project glossary—inside **that project's own instruction file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.cursor/rules/`)** rather than modifying the global plugin.

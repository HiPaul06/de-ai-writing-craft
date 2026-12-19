# English AI Writing Patterns & Fixes

Synthesized from community writing guides (including Wikipedia's *Signs of AI writing*) and academic stylistics. Patterns are ordered strongest-first. Treat them as diagnostic signals, not mechanical blacklists. **Fluency, complete causality, and authentic speaker voice always outrank deleting words.** Before editing existing drafts, apply the **Universal Surgical Kernel** (`SKILL.md`): freeze strong paragraphs, fix causal/referent/unit errors before style, rebuild stiff passages from the real speaker's vantage point (never just run a buzzword eraser over an AI PR skeleton), and read revised spans aloud with adjacent untouched sentences.

> **Routing Firewall (`en-coursework` vs `patterns-en`):** This file targets software/engineering notes, technical reports, senior journal manuscripts, and localized human-draft edits. When drafting or rebuilding **standalone English essays, coursework, social/policy/history arguments, literary close readings, memos, or formal proposals/letters**, stop and load **`references/en-coursework.md` + `references/en-genre-blueprints.md`** instead so coursework retains unpacked student reasoning rather than compressed engineering/op-ed prose.
>
> **Short-Form & Summary Lock (`<= 250 words` or single-paragraph summaries):** Keep explicit causal links (`because`, `so`, `however`, `which means`) and reader context intact; never crush explanations into telegraphic note fragments or drop explicit constraints/commitments just to sound punchier.

## Tier 1: Staging Instead of Stating (Act on One Sighting)

### 1. Not X, but Y (False Contrasts & Register Camouflage)
- **Watch for:** `not X, but Y`; `not just/only/merely X, but (also) Y`; `it's not X, it's Y`; split across sentences (`This does not mean X. It means Y.`); clipped negative tails (`..., no guessing`); and **register-camouflaged formal variants** (`Far from being merely X, Y is in fact Z.`, `Rather than simply X, Y represents Z.`, `X was never solely about A; instead, it reflects B.`, `More than a mere X, Y embodies Z.`).
- **Problem:** Invents a strawman negative half (or dresses the same template in formal journal phrasing) so the positive half sounds bigger without adding information.
- **Fix:** State the claim directly. Keep a contrast only when the negative half corrects a real misconception or both halves carry distinct facts.
- *Before:* `This isn't just a UI update; it's a paradigm shift in how users interact with data.` / `Far from being merely an archival footnote, this treaty embodies a transformative redefinition of sovereignty.`
- *After:* `The update replaces multi-step exports with one-click filtering.` / `The 1898 treaty shifted customs authority from provincial governors to the central treasury.`

### 2. One-Line Closers, Dramatic Fragments & All-Harmony Paragraph Endings
- **Watch for:** Standalone one-sentence paragraphs restating the previous point (`That is the real win.`, `Let that sink in.`, `That distinction matters.`); trailing verdicts (`Overall, these results justify...`, `This highlights the importance of...`, `Ultimately, ...`); stacked fragments (`No shortcuts. No compromises. No noise.`); and **all-harmony paragraph endings** where *every* paragraph closes on an uplifting broadcast sweep (`...shaping the enduring vitality of the field.`, `...laying the groundwork for a more inclusive order.`).
- **Fix:** Cut restatements; merge empty fragments into one concrete sentence; let paragraphs end quietly on a real measurement, consequence, or unresolved tension. *(Do NOT delete plain empirical reporting sentences like `These results show that batching cuts latency by 14%.`—those carry concrete evidence, not moralizing fluff.)*

### 3. Pseudo-Profound Aphorisms
- **Watch for:** `At its core`, `what really matters is`, `the real question is`, `fundamentally`, `the deeper issue`, `X is the currency/language/architecture/mirror of Y`, `X becomes a trap`.
- **Fix:** Strip the aphorism and state the actual mechanism or causal relation.

### 4. Staged Run-Ups
- **Watch for:** `Let's dive in`, `Let's explore`, `Here's what you need to know`, `Without further ado`, `Here's the thing`, `Honestly?`, `The hard part is...`, `It is important/worth noting that...`, `Needless to say`.
- **Fix:** Delete the frame and begin directly with the claim.

### 5. Arguing With No One & Macro-Level Polemic Hijacking
- **Watch for:** Sentence-level phantom objections (`I'm not saying X, but...`, `To be clear, this isn't about...`, `A tempting approach would be...`, `Some might argue...` when nobody made that argument), **and macro-level polemic hijacking**—turning a straightforward expository or separate-example prompt (e.g., *"Discuss X through Case A and Case B"*) into a manufactured clash of two rival academic schools or a forced A-vs-B showdown just to sound "critically engaged."
- **Fix:** Remove phantom objections and respect **prompt-focus supremacy**. Engage rival theories or cross-case contrasts when the prompt or evidence genuinely calls for debate; when asked to expound a theme through separate cases or present neutral empirical findings, let each case or variable stand cleanly on its own terms.

### 6. Chatbot, Meta-Document & Wrong-Reader Residue
- **Watch for:** `Certainly!`, `Great question!`, `I hope this helps`, `As of my knowledge cutoff`, `While specific details are limited, it appears...`, opening a section by repeating its heading (`## Latency\n\nSpeed matters.`), narrating the document or prior draft instead of the subject (`The table below compares...`, `This section was revised to...` *weak alone—keep real provenance, methods, or release-note diffs*), or re-explaining premises the reader just gave you (`As you know, we agreed that...` before finally giving the yes/no answer).
- **Fix:** Cut wrapper chatter; lead with the decision or answer in replies and memos; if evidence is missing, state plainly what the sources omit rather than guessing motives or padding facts.

## Tier 2: Formulaic Rhythm, Framing & Academic Slop

### 7. Forced Triads
- **Problem:** Grouping ideas into threes by habit (`innovation, inspiration, and insights`; three parallel examples that say the same thing).
- **Fix:** Keep three items only when three distinct things exist; otherwise use two, merge duplicates, or develop the strongest example.

### 8. Monotone Syntactic Architecture, Adjacent Isomorphism & Performative Staccato
- **Problem:** Two opposite failure modes both scream AI:
  - **(a) Adjacent sentence isomorphism, twin-template section openings & monotone SVO chains:** consecutive sentences sharing the exact same grammatical skeleton (`<System A> reached 92% accuracy. <System B> dropped to 81% accuracy.`), consecutive section openers stamped from one fill-in-the-blank frame (`The relationship between A and X centers on...` / `The relationship between B and X manifests as...`), source-by-source bullet summaries (`Author A found X. Author B found Y.`), or formulaic ordinal chains (`First, ... Second, ... Third, ... Fourth, ... Fifth, ...`).
  - **(b) Performative staccato over-correction:** artificially chopping smooth ideas into clipped 4–7 word punchlines (`"X is out. Y is out too."`, `"It cannot run offline."`) just to inflate sentence-length variance.
- **Fix:** Do NOT manufacture fake burstiness ("不制造参差") and do NOT merely mask a 1-2-3 study list via "syntactic shuffling" (opening three consecutive paper summaries with `On X...`, `When Author...`, and `Y also..., as Author documented...` without real synthesis). Instead, group sources by shared mechanism or trade-off, vary **syntactic architecture** naturally (subordinate/concessive clauses, embedded caveats, active and natural passive), and repeat plain core nouns (`the cache`, `latency`, `the parser`) rather than cycling synonyms (`engine / framework / pipeline / runtime`). When splitting a long cited sentence, keep citation attribution unambiguous on every borrowed clause so no claim becomes uncited.

### 8b. Stat-Cannon Compression, Citation Parades & the Simplification Pendulum
- **Problem:** Under tight word limits or "make it clearer" revisions, LLM prose swings between two extremes across both STEM and humanities/social-science writing:
  - **(a) Left overshoot (Stat-cannon & Citation Parade):** Packing 12+ raw numbers/tuples into a 100-word paragraph (`Config A (4 cores, 2.4 GB RAM) averaged 18.4 ms (P95 24 ms...)`), OR cramming 15+ single-sentence citations and unexplained terms into a short essay with zero **analytical dwell-time**—skimming each example in one sentence before jumping to the next.
  - **(b) Right overshoot (Patronizing Quote Glossing & Ornamental Citations):** Dropping a straightforward primary or scholarly quotation in an academic paper and immediately spoon-feeding a specialist reader (`"...", meaning that ...` / `In other words, this simply means...`), or pairing elementary explainer prose with dense archival footnotes whose arguments never actually enter the reasoning.
- **Fix:** Put dense parameter matrices in tables or appendices; in short essays, cut minor side-threads and spend genuine analytical dwell-time unpacking 2–4 core cases or findings. Match assumed reader level—weave quotations directly into analysis for academic audiences (while preserving legitimate plain-language definitions when writing popular science, policy explainers, or business memos for general readers), and keep only citations the prose substantively engages.

### 8c. Paragraph-End Moralizing Wrap-Ups, Zero-Jump Over-Cohesion & "Journal Editor" Over-Polish
- **Problem:** Even with zero buzzwords, experienced reviewers spot three "too-clean" tells:
  1. **Fronted `-ing` gerund/participial opener chains** (`Maintaining...`, `Applying...`, `Converting...`, `Reviewing...`, `Auditing...`, `Automatically flagging...`) repeating across consecutive paragraphs.
  2. **Detached textbook thesis openers on 3+ consecutive paragraphs** (`Prior surveys report mixed results...`, `Field evaluations highlight similar bottlenecks...`, `Vendor documentation reveals further limits...`) followed by identical 3–5 sentence evidence blocks.
  3. **Zero breathing room & tidy wrap-up closers** (`These findings justify...`, `That gap supports...`) where every sentence runs at maximum abstract compression without natural plain-English explanatory pivots.
- **Fix:** Limit fronted `-ing` sentence openers to ≤3 across a 3,000-word report and never stack them in consecutive paragraphs; open most sentences with plain concrete subjects or natural `When...` / `If...` / `In practice, ...` frames. Enter some survey paragraphs directly through the concrete study, edge case, or practical constraint instead of announcing an abstract thesis sentence every time. Allow grounded explanatory clauses (`The catch is that...`, `One unexpected result came from...`, `In practice, that means...`) while preserving full technical accuracy—never inject fake typos or broken grammar.

### 9. Dash Overuse (`—`, `–`, ` -- `)
- **Problem:** Using em dashes as an all-purpose connector avoids deciding the logical relationship between clauses.
- **Fix:** Replace em/en dashes with periods, commas, colons, or parentheses unless the author's writing sample uses them (then match that rate). Never touch hyphens/dashes inside code, commands, paths, URLs, or numeric ranges.

### 10. Formulaic Sentence-Start Signposts
- **Watch for:** Heavy chains of `Moreover,`, `Furthermore,`, `Additionally,`, `In addition,`, `Consequently,`, `Notably,`, `Importantly,`, `Crucially,`.
- **Fix:** Order sentences so logic carries the transition. Keep a transition word only when it signals a genuine contrast, concession, or causal pivot.

### 11. Stacked Hedges, Defensive Writing ("Preemptive Disclaimers") & Claim Retraction
- **Watch for:**
  - *Stacked hedges:* `may potentially suggest`, `could possibly indicate`, `it seems reasonable to tentatively infer`, `to some extent`, `in some sense`, `under certain conditions`.
  - *Concession-first self-undermining:* Opening an abstract, introduction, or contribution with an apology (`While our evaluation is limited to a single benchmark, we tentatively explore...`, `Although preliminary and constrained by sample size...`, `Unfortunately, our method only...`).
  - *Negative scope disclaimers:* `This work does not claim to solve X, nor does it intend to replace Y; rather, it merely investigates...`.
  - *Limitation bleed:* Repeating `further research is needed` / `despite these limitations` across Abstracts, Results, and Conclusions instead of consolidating honest limits inside a dedicated `Limitations / Threats to Validity` section.
  - *Silent claim retraction:* Downgrading an evidence-backed finding (`reduces latency by 18%`) into timid prose (`may potentially contribute to modest reductions`) when asked to "make it more rigorous."
- **Fix (Anti-Defensive Pillars — without overclaiming):**
  1. Lead with the evidenced finding (**claim-forward**), stating concrete scope positively (`On dataset X (n = 120), the pipeline reduces latency by 18%`).
  2. Keep **one** calibrated hedge only where genuine uncertainty exists; never stack hedges or retract solid data.
  3. Move real methodological caveats cleanly into a dedicated `Limitations` / `Threats to Validity` section.
- *Before:* `While preliminary and constrained to a single hardware tier, this study does not claim to replace cloud inference; rather, it tentatively suggests that caching may potentially improve responsiveness to some extent.`
- *After:* `On single-GPU edge hardware, local caching cuts median response latency by 28% across our four benchmark workloads.` *(Move multi-hardware generalizability cleanly to `## Limitations`.)*

### 12. Weak-Verb / Nominalization Padding & Predicative Hyphens
- **Watch for:** `serves as` / `stands as` / `functions as` (use `is`), `boasts` / `features` / `offers` (use `has`), `perform an analysis of` (use `analyse`), `due to the fact that` (use `because`), `in order to` (use `to`).
- **Hyphens:** Keep compound hyphens before nouns (`a high-quality dataset`), drop them after nouns (`the dataset is high quality`) unless permanently hyphenated in standard usage.

## Tier 3: Inflation, Vague Claims & Stock Vocabulary

### 13. Inflated Significance & Stock Outlooks
- **Watch for:** `plays a pivotal/crucial role`, `stands as a testament to`, `marks a milestone`, `evolving landscape`, `paves the way for`, `indelible mark`, `Despite these challenges, ... continues to thrive`, `Challenges and Future Outlook`, `exciting times ahead`.
- **Fix:** Name the actual mechanism, scope, or consequence (`accounts for 40% of variance`, `reduced error from 12% to 4%`), or end on the last concrete point.

### 14. Shallow `-ing` Participial Tails
- **Watch for:** Sentences ending with `, highlighting...`, `, underscoring...`, `, fostering...`, `, reflecting...`, `, showcasing...`, `, ensuring...` that bolt generic significance onto a plain fact.
- **Fix:** Cut the tail, or keep it only if it states a concrete, supported effect.

### 15. Promotional Hype & Stock AI Vocabulary Clusters
- **Watch for clusters of:** `delve`, `tapestry`, `interplay`, `intricate`/`intricacies`, `realm`, `landscape` (abstract), `meticulous(ly)`, `pivotal`, `paramount`, `multifaceted`, `holistic`, `seamless(ly)`, `robust` (figurative; keep technical uses like `robust regression`), `leverage`, `harness`, `empower`, `unlock`, `showcase`, `underscore`, `myriad`, `plethora`, `groundbreaking`, `game-changing`, `unprecedented`, `breathtaking`, `nestled`, `vibrant`, `rich` (figurative).
- **Rule:** One formal word is rarely an issue; clusters or vague replacements for concrete verbs/nouns are.

### 16. Borrowed Authority & Fake Scope
- **Watch for:** `experts argue`, `research shows`, `many studies suggest`, `a wide range of`, `comprehensive analysis`, `significant improvement` (without statistical support or numbers).
- **Fix:** Name the source, count, range, or test if present in the draft. **Never silently delete `research shows` and leave an unverified claim standing as bare fact**—keep the attribution intact and flag `[citation needed]` outside the text unless the user explicitly authorizes removing the claim.

### 17. Decorative Formatting, Buzzword-Eraser Patching & Deep Essay Monotony
- **Formatting:** Watch for bold labels on every bullet (`- **Speed:** Speed improved...`), Title Case on casual headings, decorative emojis (`🚀`, `💡`), horizontal rules between every section, and opening a section by repeating its heading verbatim. Convert redundant labeled bullets into clean prose or direct bullets; reserve bold for genuine scannable anchors.
- **No buzzword-eraser patching & no "punchy overcorrection":** Removing `"seamlessly"`, `"tapestry"`, and `"not merely X, but Y"` fails if you fall into *either* extreme:
  - *PR/changelog skeleton:* `Our latest X makes... The new pipeline uses... Beyond latency, ...` → rebuild from the real practitioner's perspective (`We moved X off Y because...`) and **weave preserved unattributed claims (`Studies show...`) smoothly into the flow** rather than dropping them in as an unbridged brick (still flagging `[citation needed]` outside).
  - *Over-corrected "punchy/epigrammatic" sheen:* Do not replace formal critical prose with abrupt staccato topic drops (`The courtroom offers no relief.`), manicured aphoristic antitheses (`X explains A, but does not excuse B`), or triple-hammer endings that repeat the same conclusion three ways in a row. In `formal` analytical writing, keep a calm, authoritative register, state the conclusion *once* with precision, and let sentence lengths vary naturally with the argument.
- **No diplomatic 4-beat essays or unsolicited 1-2-3 prescriptions:** In commentary and analytical pieces, stop once the explanation lands—never bolt on an unasked `"First clean X, second assign Y"` prescription paragraph or a soft reconciling moral closer. On multi-paragraph essays and reviews, check the first sentence of each paragraph in order and inspect the **middle third** where LLM prose sags into predictable filler.

## Protection Rules (Do Not Overcorrect)

- **Calibration, human-draft slack & natural English handwriting:** Aim at the natural human band rather than inverting every AI habit into an opposite extreme. Leave ordinary linking sentences intact; if a passage is already clean, return it unchanged (clean No-Op). When polishing a human-written draft, preserve the author's linear phrasing, deliberate abstraction level, and **register-appropriate English handwriting**—in personal essays, blogs, columns, and dialogue, natural contractions (`don't`, `it's`, `we've`, `wasn't`), brief self-interruptions, and plain conversational pivots are empirically human markers (the English counterpart to Chinese modal particles `呢/吧/啊`). Keep them when polishing human non-academic prose, but **never** inject casual contractions into formal academic papers or legal documents. Avoid inventing symmetrical aphorisms, and audit only the spans you edited.
- **Separate cleanup from tone-down:** Do not flatten explicit commitments (`zero downtime`), verifiable scale, author criticism, or *quoted/reported promotional claims* unless the user explicitly asks to tone down hype.
- **Plain / ESL-friendly register (`plain`, default):** Prefer everyday B1–B2 verbs and nouns over obscure C2/GRE words (`marginally`, `solely`, `wholly`, `equate`, `diverge`, `erode`, `scrutiny`, `contenders`). Use plain `but` naturally instead of overusing `while`/`whereas`/`yet`, keep sentences comfortable (avoid 38+ word walls), and skip mid-paragraph bolding inside academic prose. Switch to `formal` register when the user requests journal-level C1–C2 prose.
- **Domain terms:** Never replace genuine technical terms (`robust estimator`, `gating mechanism`, `real-time pipeline`, `significant at p < 0.01`).
- **Human signals to keep:** Concrete specifics, honest caveats, uneven detail distribution, natural short-and-long sentence variation, and deliberate voice in personal or analytical writing.

# Style DNA & Optional Voice Presets (正向风格基因抽取与可选文风)

Removing AI templates clears away bad habits, but strong writing also needs an intentional voice. Use this guide **only** when the user wants to match their own writing style, align with a target publication, or apply an intentional non-academic essay/report voice.

> **Hard Guardrails:**
> 1. **Never do celebrity cosplay.** Do not mimic living or famous writers by stuffing catchphrases, dated slang, or caricature tics. Extract transferable structural and cognitive mechanics instead.
> 2. **Never apply literary presets to academic papers.** Academic papers must stay disciplined, evidence-bound, and domain-appropriate; for academic papers, extract Style DNA strictly from the author's own past prose or 2–3 exemplars from the target journal/venue.
> 3. **Never anchor on AI drafts.** Confirm every author sample was written by a human before extracting Style DNA.
> 4. **Voice Transfer ≠ Structure Copy (语体迁移 ≠ 照搬他题篇章骨架).** When a human sample covers a *different* task or genre (e.g., a single-text close reading vs. a separate-example exposition or empirical report), **never** copy the sample's section headings, paragraph allocation, or polemical template onto the new topic. Let the target prompt dictate macro-architecture; transfer only compatible mechanics such as cognitive clarity, register discipline, analytical dwell-time, and sentence cadence.
> 5. **No Surface Token Mimicry & Match Assumed Reader Level (严禁表层撒粉与错配读者门槛).** Never simulate a voice by sprinkling surface tokens over an unchanged skeleton—whether archaic particles (`亦`/`故`/`惟`), forced slang (`说白了`/`硬核`), or hollow theory buzzwords (`范式`/`语境`). Lock both the **register baseline** and **assumed reader knowledge**: specialist academic papers should not inject patronizing lay translations (`，意思是……`) after straightforward quotes, whereas popular science, policy explainers, or lay reports legitimately gloss unfamiliar jargon or archaic terms (`即指……`/`换句话说……`).
> 6. **Workspace Isolation & Multi-Genre Neutrality (工作区隔离与多文体中性):** Keep user-specific Style DNA cards strictly local to that project or conversation unless the user explicitly asks to persist them globally. Never treat one sub-genre's aesthetic (e.g., Hong Kong semi-classical humanities prose with zero parentheses/semicolons, or sharp polemical commentary) as the universal template for Mainland empirical papers, STEM methods, business memos, journalism, or casual essays.

---

## 1. The 8-Dimension Style DNA Extractor (From 1–5 Real Samples)

When the user supplies genuinely human-written texts (their own previous essays/reports, or 2–3 high-quality target-journal articles), analyze them across eight concrete dimensions instead of vague adjectives:

1. **Opening & Entry Move:** How does a section start? (Concrete puzzle, empirical discrepancy, direct claim, brief scene, or immediate method scope—never grand era-framing or anonymous strawmen like `不少人往往以为……`.)
2. **Sentence Architecture & Pacing:** Typical clause complexity, preferred subordination patterns, natural subject-position shifts, and whether core analytical pushes unfold in longer progressive sentences rather than locking into a uniform middle-length metronome (avoiding fake staccato too).
3. **Concrete-to-Abstract Ratio & Analytical Dwell-Time:** How fast does each paragraph move from concept to concrete numbers, artifacts, textual details, or cases—and how long does the author stay inside one example to dissect it rather than listing ten examples in passing?
4. **Lexical Register, Assumed Reader & Domain Anchoring:** Everyday plain verbs vs poised formal/semi-classical vocabulary; technical term density; whether quotations are analyzed directly (assuming a knowledgeable reader) vs glossed for lay audiences.
5. **Epistemic Stance & Source Engagement:** Restraint vs assertiveness; first-person usage (`I / we / 本文 / 笔者` vs impersonal); **how the author handles evidence and competing views** (in neutral empirical work, precise boundary conditions and balanced weighing; in polemical or evaluative essays, direct dissection of rival assumptions). Match the stance required by the target task—do not inject artificial combativeness into neutral empirical papers, and do not flatten an explicitly evaluative argument into timid symmetry.
6. **Paragraph Progression & Breathing Room:** Uneven paragraph depth, topic-shift abruptness (natural leaps vs explicit signposting), and how paragraphs end (quiet fact/consequence or sharp analytical verdict—not repetitive moralizing takeaways).
7. **Punctuation & Citation-Integration Habits:** Tolerance for parentheses, colons, semicolons, and em dashes (`—` / `——`); quotation style (`“”` vs `「」`); how scholars are woven into prose (named and engaged inline vs parenthetical/footnote-only).
8. **Explicit Taboos:** Words, framing patterns, or formatting habits the author noticeably avoids.

### Reusable Style DNA Output Format (Save to Project-Local Instructions)

Deliver the extracted profile as a compact block the user can paste into a specific project's `AGENTS.md` (or `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/`) so global rules stay clean:

```markdown
## Project Style DNA (Extracted from Human Exemplars)
- **Genre & Register:** [e.g., CS Systems Conference Paper / Chinese Tech Essay]
- **Opening Habit:** [e.g., Enters via concrete failure mode or benchmark gap in sentence 1]
- **Sentence Rhythm:** [e.g., 16–22w English / 28–45 char Chinese; mixes conditional openers with plain SVO]
- **Vocabulary Discipline:** [e.g., Exact domain metrics, plain everyday verbs, zero buzzwords]
- **Voice & Hedging:** [e.g., Active "we", single calibrated hedge on preliminary results]
- **Punctuation & Layout:** [e.g., Minimal em dashes, tables for multi-metric grids, no mid-prose bold]
- **Keep / Avoid:** [2–3 concrete habits to preserve + 2–3 anti-patterns to avoid]
```

---

## 2. Optional De-Caricatured Presets (Non-Academic Only: `literary` & `report`)

Use **only** when the user asks for a distinct voice on essays, commentary, book/film reviews, blogs, or direct memos—**never on academic papers**.

| Preset | Best For | Core Mechanics (What to Do) | Guardrail (What NOT to Do) |
|---|---|---|---|
| **白描淡雅 (`plainspoken-observational`)** | 散文、随笔、生活记录、书评 (`literary`) | 重具体物象与动作细节，少抽象议论；短句自然、标点克制；写完具体画面或细节就自然收束，不做段尾升华。 | 不装古风、不堆叠四字抒情词、不虚构作者未提供的童年/个人经历。 |
| **智性直白 (`lucid-skeptical`)** | 观点专栏、文化评论、深度随笔 (`literary`) | 以清晰逻辑推演替代空洞说教；直面矛盾与荒谬，用克制的反讽或平实类比说透问题，敢亮明判断而非两头骑墙。 | 不硬凑网络梗、不滥用破折号夹注、不强行卖弄冷幽默。 |
| **冷峻极简 (`austere-incisive`)** | 杂文、犀利评论、短评 (`literary`) | 删尽多余形容词与缓冲副词；靠事实对照和精准动词产生力量；句子干脆利落，段落干净紧凑。 | 不搞人身攻击、不把正常复杂逻辑砍成碎片化“三词短句连发”。 |
| **极客推演 (`first-principles-essay`)** | 技术长文、产品复盘、工程备忘录 (`literary` / `report`) | 从一个真实困惑或工程反直觉现象切入，像面对面给同行讲清楚一样逐步推演；结论前置、用日常短词讲透复杂机制。 | 不堆砌咨询黑话（赋能/闭环/leverage/holistic）、不靠满屏粗体列表凑结构。 |

---

## 3. Academic Paper Style DNA (Cross-Disciplinary Target-Venue Alignment)

When revising or drafting a Chinese or English academic paper (`academic`), **never** apply literary presets above, and **never** force one discipline's sub-style onto another. Instead, if the user wants stronger scholarly naturalness:
1. Ask for 1–3 human-written essays or paragraphs from the author, or 1–2 published papers from their target venue (e.g., IEEE, ACL, Nature, CSSCI/CSCD journals, or Hong Kong/Taiwan humanities journals).
2. Extract **universal academic mechanics** first (applicable across STEM, social sciences, and humanities):
   - **Literature & source synthesis:** How the venue groups prior work around mechanisms, tensions, or gaps—engaging cited premises substantively rather than hanging silent "ornamental citations" on generic truisms.
   - **Analytical dwell-time over rapid lists:** Spending enough space inside core experiments, datasets, or textual examples to unpack causality rather than skimming 15 items at one sentence each.
   - **Sentence architecture & table/prose split:** Natural subject-position rotation, clean separation of dense metrics into tables, and avoiding both robotic uniform cadence and chopped staccato.
   - **Assumed-reader calibration:** Matching domain terminology and explanation depth to peers or instructors—never dumbing down scholarly prose into casual chat or patronizing glosses.
3. Apply **discipline-specific lenses ONLY when they match the paper's actual field & prompt**:
   - **STEM / Engineering / Empirical Social Science (incl. Mainland CSSCI/CSCD):** Direct condition-bound claims (`在 X 条件下`), objective multi-factor weighing (`一方面…另一方面…` is completely legitimate when weighing real empirical factors), plain modern vernacular Chinese with standard parentheses/colons/semicolons where clear, and crisp data-anchored paragraphs.
   - **Humanities / Literary & Historical Analysis (incl. HK/TW semi-literary register when requested):** Direct textual/archival engagement preserving sharp primary quotations, deeper dwell-time on key passages, and calibrated argumentative edge **when the prompt calls for critique or debate** (without forcing rival straw-theories onto straightforward expository prompts).
4. Preserve 100% factual fidelity, terminology accuracy, and institutional referencing rules.

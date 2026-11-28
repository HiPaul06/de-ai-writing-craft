# Style DNA & Optional Voice Presets (正向风格基因抽取与可选文风)

Removing AI templates clears away bad habits, but strong writing also needs an intentional voice. Use this guide **only** when the user wants to match their own writing style, align with a target publication, or apply an intentional non-academic essay/report voice.

> **Hard Guardrails:**
> 1. **Never do celebrity cosplay.** Do not mimic living or famous writers by stuffing catchphrases, dated slang, or caricature tics. Extract transferable structural and cognitive mechanics instead.
> 2. **Never apply literary presets to academic papers.** Academic papers must stay disciplined, evidence-bound, and domain-appropriate; for academic papers, extract Style DNA strictly from the author's own past prose or 2–3 exemplars from the target journal/venue.
> 3. **Never anchor on AI drafts.** Confirm every author sample was written by a human before extracting Style DNA.

---

## 1. The 8-Dimension Style DNA Extractor (From 2–5 Real Samples)

When the user supplies 2–5 genuinely human-written texts (their own previous essays/reports, or 2–3 high-quality target-journal articles), analyze them across eight concrete dimensions instead of vague adjectives:

1. **Opening & Entry Move:** How does a section start? (Concrete puzzle, empirical discrepancy, direct claim, brief scene, or immediate method scope—never grand era-framing.)
2. **Sentence Architecture & Pacing:** Typical clause complexity, preferred subordination patterns, natural subject-position shifts, and where shorter sentences land for emphasis (without fake staccato).
3. **Concrete-to-Abstract Ratio:** How fast does each paragraph move from concept to concrete numbers, artifacts, cases, or sensory details?
4. **Lexical Register & Domain Anchoring:** Everyday plain verbs vs formal Latinate/classical vocabulary; technical term density; tolerance for idioms or metaphors.
5. **Epistemic Stance & Voice:** Restraint vs assertiveness; first-person usage (`I / we / 本文 / 笔者` vs impersonal); how caveats and counterarguments are introduced.
6. **Paragraph Progression & Breathing Room:** Uneven paragraph depth, topic-shift abruptness (natural leaps vs explicit signposting), and how paragraphs end (quiet fact/consequence vs explicit link).
7. **Punctuation Habits:** Tolerance for parentheses, colons, semicolons, and em dashes (`—` / `——`); quotation style (`“”` vs `「」`).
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

## 3. Academic Paper Style DNA (Safe Target-Journal Alignment)

When revising or drafting a Chinese or English academic paper (`academic`), **never** apply literary presets above. Instead, if the user wants stronger scholarly naturalness:
1. Ask for 2–3 paragraphs they wrote themselves, or 1–2 published papers from their target venue (e.g., IEEE, ACL, Nature, or a target Chinese CSSCI/CSCD journal).
2. Extract **only scholarly structural habits**: how the venue handles Literature Review synthesis, how it balances topic-fronting vs standard SVO sentences, how tightly it pairs claims with evidence, and how it separates dense tables from reasoning prose.
3. Preserve 100% factual fidelity, terminology accuracy, and institutional referencing rules.

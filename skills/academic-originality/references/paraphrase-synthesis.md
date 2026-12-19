# Safe Paraphrasing & Multi-Source Synthesis Guide

Concrete Chinese and English patterns showing how to eliminate verbatim overlap and patchwriting while improving academic quality.

---

## 1. English Example: From Copy to Synthesis

**Original Source (Hypothetical Smith, 2023):**
> "On-device speech recognition lowers cloud bandwidth costs and protects user privacy in everyday settings, but limited memory and background noise still degrade transcription accuracy during fast conversations."

- **Bad — Verbatim without quotes:**
  > On-device speech recognition lowers cloud bandwidth costs and protects user privacy in everyday settings, though limited memory and background noise degrade transcription accuracy during quick conversations (Smith, 2023).
  *(Fails similarity checks and academic integrity: almost identical phrasing.)*

- **Still Bad — Patchwriting (synonym swapping):**
  > Local gadget voice decoding cuts remote server transmission fees and shields personal confidentiality in routine surroundings, yet constrained storage and ambient interference continue to hurt wording precision in rapid talks (Smith, 2023).
  *(Distorts standard terms like "on-device speech recognition" and "background noise" into awkward jargon while keeping the exact clause skeleton.)*

- **Good — Legitimate Structural Paraphrase:**
  > Running speech models locally avoids cloud transfer costs and keeps audio off external servers, yet fast talk in noisy rooms still lowers accuracy because mobile devices have tight memory budgets (Smith, 2023).
  *(Keeps accurate technical concepts, changes causal framing and sentence architecture, clearly attributed.)*

- **Best — Multi-Source Synthesis + Analytical Link (ideal for Literature Reviews):**
  > While local inference reduces bandwidth cost and exposure of raw audio compared with cloud APIs (Smith, 2023), memory caps and ambient noise remain primary error sources in real conversations (Smith, 2023; Lee et al., 2024). For a field-interview note tool, this trade-off means adding a lightweight noise filter before transcription rather than relying on an uncompressed cloud model.
  *(Synthesizes two sources around a shared trade-off and ties directly to the writer's own design implication.)*

---

## 2. 中文示例：从照搬到多源综合

**原始文献（示例：张明，2023）：**
> “端侧语音识别显著降低了云端带宽成本并保护了日常场景下的用户隐私，但在快速对话条件下，内存受限与环境噪声仍会导致转写准确率下降。”

- **错误——近逐字照搬：**
  > 端侧语音识别明显降低了云端带宽成本并保护了日常环境下的用户隐私，但在快速对话情况下，内存受限和环境噪声仍然造成转写准确率下降（张明，2023）。

- **同样错误——机械同义词洗稿（既损专业度又像机翻）：**
  > 设备端话音辨识大幅削减了远程网络通道开销且守卫了平常情景中的使用者私密性，然而于迅捷交谈状态下，存储空间拘束及四周杂音依旧引发文字记录准度走低（张明，2023）。

- **合规——结构重构改写：**
  > 将语音模型部署在本地既能省去云端流量开销，也能避免原始录音上传；不过受限于终端内存容量，嘈杂环境中的快速对话依然容易拉高转写错误率（张明，2023）。

- **更佳——多源综合 + 联系本文设计：**
  > 相比云端接口，本地语音推理降低了传输成本与隐私暴露风险（张明，2023），但在真实对话中仍受制于终端内存与背景噪声（张明，2023；李华等，2024）。因此，本文在访谈记录工具中先加入轻量降噪模块，再执行端侧转写，而非直接照搬云端大模型参数。

---

## 3. What MUST NOT Be Distorted During Paraphrasing (防“降重惨案”与口径失真)

Never substitute awkward synonyms or alter precision for:
- **Established domain terms & standard acronyms:** e.g., `convolutional neural network`, `speech recognition`, `informed consent`, `随机对照试验`, `梯度下降`, `置信区间`.
- **Proper nouns, datasets, legislation, and named frameworks:** e.g., `GDPR`, `PyTorch`, `Transformer`, `ISO/IEC 25010`.
- **Exact formulas, numbers, units, and statistical expressions:** e.g., `p < 0.05`, `F1 = 0.87`, `n = 120`.
- **Quantitative baselines, causal strength & subgroup scope:** Never turn `percentage points / 百分点` into `%` (e.g., dropping from `20%` to `15%` is `5 percentage points` or `25%`, never `5%`), never swap `median / 中位数` with `mean / 均值`, never upgrade `is associated with / 相关` into `causes / 导致`, and never drop sample boundaries (`among first-semester students` ≠ `all students`).
- **Standard definitions or legal clauses when exact wording matters:** quote them cleanly with quotation marks and page/section citation instead of mangling the wording.

---

## 4. High-Similarity Hotspots & How to Fix Them

| Section | Why similarity spikes | Structural fix |
|---|---|---|
| **Prompt, Case Packet & Lecture Slides / 题目、案例包与讲义 PPT** | Echoing clause skeletons from the instructor's prompt, Data File, or slides—colliding with both the handout and classmates' Turnitin papers | Strip handouts down to bare numbers, dates, and proper names before drafting; organize paragraphs around your analytical answer rather than the handout's bullet order |
| **Literature Review / 文献综述** | Paper-by-paper summaries copying each abstract's sentence order | Group by **theme, method, or conflict**; synthesize 2–4 papers per paragraph; end each thematic block with what gap remains for *your* study |
| **Methodology / 研究方法** | Copying generic textbook descriptions of standard algorithms or research methods | Cut textbook primers; write specifically about **your** parameters, input format, sample size, hardware/software version, and *why* you chose them over alternatives |
| **Background & Definitions / 背景定义** | Lifting encyclopedic opening definitions verbatim | Keep definitions brief, cite one primary/authoritative source, and pivot immediately to the concrete problem of your report |
| **Tables & Checklists / 表格与标准清单** | Copying published rubric/criteria wording row-by-row | Paraphrase criteria into concise analytical dimensions tailored to your comparison, and cite the source framework in the table caption |

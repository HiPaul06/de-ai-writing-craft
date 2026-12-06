# Interactive Revision Mode (交互式修订模式 · 锁定项 + 等义/猜的分级 + 一键撤销)

> **On-Demand Trigger (严格按需加载):** Load this guide **ONLY** when the user explicitly requests a tracked/interactive revision—such as `"出修订稿"`, `"修订模式"`, `"逐条列出改动让我选"`, `"批注式修改"`, `"track changes"`, or `"list every edit so I can approve/undo"`. Normal `"去 AI 味"` / `"润色"` requests do **not** trigger this format unless the user asks for selectable diffs.

---

## 1. Pre-Edit Assessment & Explicit Lock List (先判密度，再锁“不动项”)

Before listing any edits, read the full target text once and output two header lines:

1. **Verdict line (`判断：` / `Assessment:`):**
   - High AI-template / jargon density → `判断：AI 套话/黑话较多，执行逐条修订` (`Assessment: Dense AI framing/jargon — full itemized revision`)
   - Mostly clean human prose → `判断：原文较自然，仅做必要校对与极少减法` (`Assessment: Mostly clean human prose — light copyedit only`). Do **not** flatten idioms, deliberate metaphors, or natural voice just to manufacture edits; if zero justified edits exist, say `没有改动` (`No edits needed`) and return the original unchanged.
2. **Lock list (`不动：` / `Locked:`):** Explicitly list exact strings that must remain verbatim across every edit (write `无` / `None` if none apply):
   - Author-coined names for roles, methods, stages, frameworks, or concepts (and their back-references);
   - Recurring paired metaphors or structural contrasts used across the whole piece (e.g., `"上游 / 下游"`, `"cold path / hot path"`);
   - Direct quotations, interview transcripts, and reported slogans being discussed;
   - Fixed domain terms, metrics, formulas, code identifiers, and KPIs (e.g., `翻台率`, `F1`, `P95`, `客单价`), even if non-specialists might not know them.

---

## 2. Four Epistemic Edit Tags (四类改动标签，诚实区分“确定等义”与“释义猜测”)

Every proposed edit MUST carry one of four tags—never disguise an interpretive guess as a lossless equivalent:

| Tag (ZH / EN) | When to Use | Hard Rule |
|---|---|---|
| **`【等义】` / `[Equivalent]`** | Meaning, scope, certainty, and direction stay **100% identical**; swapping back produces no second reading. | Ideal for weak-verb padding (`对流程进行优化` → `优化流程`), empty wrappers, or jargon whose referent is unambiguous in context. |
| **`【猜的】` / `[Inferred]`** | The original jargon, buzzword, or dead metaphor is ambiguous (2+ possible readings), so the rewrite picks the clearest reading supported by context. | **MUST state in `理由` / `Reason` which reading was chosen and what alternative reading exists.** Never invent missing mechanisms, steps, or numbers. If the user says `"别猜 / strictly lossless"`, skip all `【猜的】` items. |
| **`【删除】` / `[Delete]`** | Pure throat-clearing, chatbot residue, decorative filler, or exact duplicate carrying zero unique facts, tone, or transitions. | Never mark a span `【删除】` if it holds a unique condition, metric, author evaluation, or necessary transition. |
| **`【校对】` / `[Copyedit]`** | Objective typo, missing character, broken punctuation, or mismatched quote marks (`“”` vs `「」`). | Do **not** flag regional standard usage (HK/TW/Mainland lexicon, UK/US spelling) or stylistically valid phrasing with two acceptable readings as `【校对】`. |

### Never Alter (Even Inside `【猜的】` Items)
- Items in the `不动:` / `Locked:` line, code blocks, URLs, frontmatter, LaTeX, tables, and citations;
- Claim strength, negation scope, modality, conditions, completion status (`planned` vs `completed`), comparative ratios, and exact numbers/units;
- Author's value judgments or criticisms (`至关重要`, `拍脑袋`) and reported/quoted claims made by third parties.

---

## 3. Exact Application & Formatting Rules (精确锚定、零偷改)

- **Unique verbatim anchors:** `原文` (`Original`) must be copied verbatim from the source (single line, no added backticks), including just enough neighboring characters so it matches **uniquely** once in the document. Keep spans tight—edit the flagged phrase, not the whole untouched sentence.
- **Direct replacement:** `改为` (`Replace`) must be the exact drop-in replacement for `原文`. For pure deletions, write `（删除）` (`(delete)`); if `原文` carried context characters for uniqueness, write only the remaining context characters in `改为`.
- **Sequential & non-overlapping:** Number items `1, 2, 3...` in document order; never overlap two items.
- **Zero stealth edits & collision check:** The delivered revised text (or edited local file) MUST equal the exact result of applying the numbered list to the original—**not a single character changed outside the list**. Before outputting, read each edited sentence aloud in its applied form so your replacement never introduces an accidental same-sentence word collision (e.g., `……平台是……的基础平台`) or dangling subject.
- **Scope respected:** Under `bounded` scope, do not delete whole sentences or merge/reorder paragraphs (place suggested whole-sentence deletions under `提示：` / `Notes:` instead). Under `in-place` scope, keep every sentence boundary intact.

### Standard Reply Template (Pasted Text / Chat Mode)

```markdown
判断：AI 套话/黑话较多，执行逐条修订
不动：翻台率、“先活下来”（引语）

## 改动清单

1. 【等义】
原文：通过引入缓存机制，从而降低了响应延迟，进而提升了吞吐量
改为：引入缓存机制后，响应延迟下降，吞吐量随之提高
理由：拆解三段式因果滑梯，语义与因果链不变

2. 【猜的】
原文：把用户心智焊死在产品上
改为：让用户形成稳定使用习惯
理由：原比喻较模糊，此处取“形成使用习惯”，也可能指“建立强烈品牌记忆”

3. 【删除】
原文：值得注意的是，本次测试
改为：本次测试
理由：空壳路标词，删去不损语义

提示：第 3 段“研究表明……”缺少具体出处，已保留原归属，建议核实并补全来源。

## 修订稿

（将上述清单逐条严格应用后的完整正文，清单之外一字不动）

回复 `撤销 2`、`撤销所有猜的`、`全部撤销`、`全收` 或 `再过一遍` 即可继续调整。
```

---

## 4. Local-File Mode & User Undo Commands (改本地文件与精准撤销)

When the user points to a local file and authorizes direct editing:
1. Read the full file, prepare `判断：`, `不动：`, and `## 改动清单`, and verify every item against the lock list and guardrails.
2. Apply **only** the listed edits to the file (leaving untouched prose, code, frontmatter, and URLs verbatim). Do **not** paste the entire file back into chat—output `判断：`, `不动：`, `## 改动清单`, any `提示：`, the updated file path, and the undo instruction line.

When the user replies afterward:
- **`撤销 <编号>` / `revert <numbers>`** or **`撤销所有猜的` / `revert all [Inferred]`:** Restore only the named items verbatim to their original wording (keeping original numbering intact so references don't shift), state in one line which items were reverted, and deliver the updated text (or update the file directly).
- **`全部撤销` / `revert all`:** Restore the original draft verbatim.
- **`全收` / `accept all`:** Confirm finalization cleanly without recopying the whole text.
- **`再过一遍` / `pass again`:** Scan the current text for missed items, **never re-proposing items the user already reverted**, continuing numbering from the last index (respecting the ≤2 active polish-pass discipline so prose is never over-sanded).

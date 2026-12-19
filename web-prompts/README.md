# Web & Desktop Chat Apps Setup (Claude / Gemini / ChatGPT)

Mainstream web and desktop chat apps (**Claude**, **Gemini**, and **ChatGPT** Workspace tiers) natively support the open **`SKILL.md` Agent Skills** standard via `.zip` upload—no manual prompt pasting required.

Download the ready-to-upload single-skill archives from [GitHub Releases](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest):
- [`humanize-prose.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose.zip) (**Recommended default — 100% pure Markdown, zero scripts:** `humanize-prose/SKILL.md` + `references/*.md`; works across all web/desktop chat apps without triggering executable-script blocks)
- [`academic-originality.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/academic-originality.zip) (**100% pure Markdown, zero scripts:** `academic-originality/SKILL.md` + `references/*.md`)
- [`humanize-prose-with-scripts.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose-with-scripts.zip) *(Optional — full sandbox bundle including `scripts/stylometry_audit.py`; use instead of `humanize-prose.zip` only in chat environments where Python code execution is enabled and allowed inside custom skills)*

*(Packaging note: Every ZIP wraps files inside its matching `<skill-name>/` top-level folder. To rebuild all three archives from source cleanly, run `python3 scripts/build_release_zips.py`.)*

---

## 1. Native Skills Upload (Claude / Gemini / ChatGPT)

1. Open your chat app's **Skills** customization page and upload **`humanize-prose.zip`** and **`academic-originality.zip`**, then enable both.
2. *(Optional Python sandbox)* If your chat app runs Python inside a sandbox and accepts scripts in skill packages (such as Claude with Code Execution enabled), you may upload **`humanize-prose-with-scripts.zip`** instead of `humanize-prose.zip`. On platforms that reject executable scripts in uploaded skills (such as Gemini Web), always use the default script-free `humanize-prose.zip`.
3. Once enabled, both skills activate automatically when you ask to draft coursework, polish prose, remove AI tone, strip defensive hedging, extract Style DNA, or check originality—or you can invoke them explicitly via `/` or `@`.

---

## 2. Fallback for Accounts Without Native Skills (Projects / Custom GPTs / Gems)

If your current plan does not yet expose native `SKILL.md` uploads:
1. Create a **Project**, **Custom GPT**, or **Gem** in your chat app.
2. Paste the full contents of [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into its system instructions.
3. *(Optional, for deeper genre & citation coverage)* Attach the reference `.md` files you use most from `skills/humanize-prose/references/` and `skills/academic-originality/references/` (and `skills/humanize-prose/scripts/stylometry_audit.py` if Python Code Interpreter is enabled).

---

## Quick Usage Tips

- Tell the assistant your **task/genre** (`en-coursework`, `academic`, `report`, `literary`, or `narrative`) and whether you want a **review first** or a **direct rewrite/draft**.
- For **English coursework** (`en-coursework`), attach your assignment prompt, rubric, and lecture notes/readings—the skill strips shared handout phrasing, verifies citations, and drafts in natural `B ~ A-` undergraduate English matched to the genre (letter, memo, mechanism explainer, close reading, or argument).
- For **English research papers**, it defaults to **Plain / ESL-friendly academic English**; say `"use formal journal register"` if you want senior C1–C2 journal prose.
- For **Chinese academic papers**, say `"按中文学术论文标准做局部去模板化润色，去叠甲并保留严谨学术语体"` to avoid casual dumbing-down and full-paragraph rewrite rebound.
- For **fiction or dialogue**, say `"按 narrative 叙事与对白规则改稿：锁死剧情设定，先修视角与指代，再去摆拍微动作和客服腔对白"`.
- For **human-written drafts** or **selectable diffs**, say `"按真人初稿轻润色，只动绊脚处、别写金句"` or `"出修订稿，列出不动项并按等义/猜的逐条标出让我选"`.
- To **match your own voice** (or a target journal), paste 2–3 human-written sample paragraphs and say `"先提取 Style DNA 再改写"`.

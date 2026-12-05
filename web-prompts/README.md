# Web & Desktop Chat Apps Setup (Claude / Gemini / ChatGPT)

**Claude (`claude.ai` / Desktop), Gemini (Web / Mac App), and ChatGPT (eligible Workspace tiers)** all support the open **`SKILL.md` Agent Skills** standard natively via `.zip` upload—no manual prompt pasting required!

Download the ready-to-upload single-skill ZIP archives from [GitHub Releases](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest):
- [`humanize-prose.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose.zip) (**Recommended default — 100% pure Markdown, zero scripts:** `humanize-prose/SKILL.md` + `references/*.md`; works everywhere, including Gemini Web/Mac, ChatGPT, and Claude without triggering executable-script blocks)
- [`academic-originality.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/academic-originality.zip) (**100% pure Markdown, zero scripts:** `academic-originality/SKILL.md` + `references/*.md`)
- [`humanize-prose-with-scripts.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose-with-scripts.zip) *(Optional — full sandbox bundle including `scripts/stylometry_audit.py`; use instead of `humanize-prose.zip` only on Claude Web/Desktop with **Code execution** enabled or other Python sandboxes)*

*(Packaging note: Every ZIP wraps files inside its matching `<skill-name>/` top-level folder required across platforms. To rebuild all three ZIPs from source cleanly with zero `__pycache__`, run `python3 scripts/build_release_zips.py`.)*

---

## Option A: Claude (`claude.ai` Web / Desktop — Native Skills, Recommended)

1. Open **Customize → Skills** (or **Settings → Capabilities → Skills**) → **Add / Upload skill**.
2. Upload **`humanize-prose.zip`** and **`academic-originality.zip`**, then toggle both **ON**. *(Optional: if you enable **Settings → Capabilities → Code execution and file creation** and want Claude to execute `scripts/stylometry_audit.py` inside its sandbox, upload **`humanize-prose-with-scripts.zip`** instead of `humanize-prose.zip`.)*
3. Claude will now load them automatically whenever your prompt asks to polish prose, remove AI tone, strip defensive hedging, extract Style DNA, or check originality.

*(Fallback: You can also create a **Claude Project**, paste [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into Project instructions, and attach the reference `.md` files.)*

## Option B: Gemini App (Mac / Web — Native Skills, Recommended)

Gemini has upgraded legacy Gems to open-standard **Skills**. Because Gemini Web Skills blocks packages that contain executable scripts (`.py`), always use the default pure-Markdown ZIPs (`humanize-prose.zip` + `academic-originality.zip`):

1. Open **Gemini** (Web or Mac app) → menu → **`Customize` → `Skills`** → **Create / Upload**.
2. Upload **`humanize-prose.zip`** and **`academic-originality.zip`** (do **not** upload `humanize-prose-with-scripts.zip` on Gemini Web).
3. In any chat, invoke a skill manually with `/` or `@`, or let Gemini auto-activate it based on your request.
4. *(Mac Gemini App + Antigravity mode)*: If you switch to the built-in Antigravity mode, install the full repository in one sentence using the main README instead.

*(Fallback: If your workspace still displays the older **Gems** UI, paste [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into Gem Instructions and attach the reference `.md` files below.)*

## Option C: ChatGPT (Web / Desktop — Native Skills or Project/Custom GPT)

**If your plan includes native Skills (Business, Enterprise, Edu, or Healthcare workspaces):**
1. Open the sidebar → **Plugins** → **Skills** tab → **Add** → **Upload from your computer**.
2. Upload **`humanize-prose.zip`** and **`academic-originality.zip`** and wait for the automatic security scan to complete.

**If your personal plan does not show native Skills yet (Project / Custom GPT fallback):**
1. Open **ChatGPT** → create a new **Project** (or **My GPTs → Create a GPT**).
2. Paste the full contents of [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into **Instructions**.
3. *(Optional, for best results)* Upload these files from the repo into **Project Files / Knowledge**:
   - `skills/humanize-prose/references/author-voice-profile.md`
   - `skills/humanize-prose/references/patterns-en.md`
   - `skills/humanize-prose/references/patterns-zh.md`
   - `skills/humanize-prose/references/genre-playbooks.md`
   - `skills/humanize-prose/references/narrative-dialogue.md` *(optional — only if you also write Chinese/English fiction, stories, or dialogue)*
   - `skills/humanize-prose/references/revision-mode.md` *(optional — only if you want selectable `【等义】/【猜的】` tracked revision lists)*
   - `skills/humanize-prose/references/style-dna.md`
   - `skills/academic-originality/references/paraphrase-synthesis.md`
   - `skills/academic-originality/references/citation-integrity.md`
4. *(Bonus)* If your plan includes **Code Interpreter / Python**, you can also upload `skills/humanize-prose/scripts/stylometry_audit.py` and ask ChatGPT to run it (`--out before.json` / `--compare before.json`) on your draft!

---

## Quick Usage Tips

- Tell the assistant your **genre** (`academic`, `report`, `literary`, or `narrative`) and whether you want a **review first** or a **direct rewrite**.
- For English academic writing, it defaults to **Plain / ESL-friendly academic English** (clear scholarly prose without obscure GRE/C2 show-off words). Say `"use formal journal register"` if you want C1–C2 journal prose.
- For Chinese academic papers, say `"按中文学术论文标准做局部去模板化润色/重构，去叠甲并保留严谨学术语体"` to avoid casual dumbing-down and full-paragraph rewrite rebound.
- For Chinese fiction, novels, or dialogue, say `"按 narrative 叙事与对白规则做局部改稿：保留剧情结果和人物设定，先修视角与指代，再去微动作复读和客服腔对白"`.
- For human-written drafts where you want light polishing or selectable diffs, say `"按真人初稿轻润色，只动绊脚处、别写金句"` or `"出修订稿，列出不动项并按等义/猜的逐条标出让我选"`.
- To match your own natural voice (or align with a target journal), paste 2–3 human-written sample paragraphs and say `"先提取 Style DNA 再改写"`.

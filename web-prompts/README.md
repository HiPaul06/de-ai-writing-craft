# Web & Desktop Chat Apps Setup (Claude / Gemini / ChatGPT)

**Claude (`claude.ai` / Desktop), Gemini (Web / Mac App), and ChatGPT (eligible Workspace tiers)** all support the open **`SKILL.md` Agent Skills** standard natively via `.zip` upload—no manual prompt pasting required!

Download the two universal single-skill ZIP archives from [GitHub Releases](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest):
- [`humanize-prose.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose.zip) (`humanize-prose/SKILL.md` + `references/` + `scripts/`)
- [`academic-originality.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/academic-originality.zip) (`academic-originality/SKILL.md` + `references/`)

*(Packaging note: Both ZIPs wrap files inside their matching `<skill-name>/` top-level folder, which is required by Claude and works cleanly across Gemini and ChatGPT. If you zip from source manually, run `zip -r humanize-prose.zip humanize-prose/` from inside `skills/`.)*

---

## Option A: Claude (`claude.ai` Web / Desktop — Native Skills, Recommended)

1. Go to **Settings → Capabilities** and make sure **Code execution and file creation** is turned **ON** (Skills rely on Claude's sandbox to read `references/` and execute `scripts/stylometry_audit.py`).
2. Open **Customize → Skills** (or **Settings → Capabilities → Skills**) → **Add / Upload skill**.
3. Upload `humanize-prose.zip` and `academic-originality.zip`, then toggle both **ON**.
4. Claude will now load them automatically whenever your prompt asks to polish prose, remove AI tone, strip defensive hedging, extract Style DNA, or check originality.

*(Fallback: You can also create a **Claude Project**, paste [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into Project instructions, and attach the reference `.md` files.)*

## Option B: Gemini App (Mac / Web — Native Skills, Recommended)

Gemini has upgraded legacy Gems to open-standard **Skills**:

1. Open **Gemini** (Web or Mac app) → menu → **`Customize` → `Skills`** → **Create / Upload**.
2. Upload `humanize-prose.zip` and `academic-originality.zip` (or upload the folders directly).
3. In any chat, invoke a skill manually with `/` or `@`, or let Gemini auto-activate it based on your request.
4. *(Mac Gemini App + Antigravity mode)*: If you switch to the built-in Antigravity mode, install the full repository in one sentence using the main README instead.

*(Fallback: If your workspace still displays the older **Gems** UI, paste [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into Gem Instructions and attach the reference `.md` files below.)*

## Option C: ChatGPT (Web / Desktop — Native Skills or Project/Custom GPT)

**If your plan includes native Skills (Business, Enterprise, Edu, or Healthcare workspaces):**
1. Open the sidebar → **Plugins** → **Skills** tab → **Add** → **Upload from your computer**.
2. Upload `humanize-prose.zip` and `academic-originality.zip` and wait for the automatic security scan to complete.

**If your personal plan does not show native Skills yet (Project / Custom GPT fallback):**
1. Open **ChatGPT** → create a new **Project** (or **My GPTs → Create a GPT**).
2. Paste the full contents of [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into **Instructions**.
3. *(Optional, for best results)* Upload these files from the repo into **Project Files / Knowledge**:
   - `skills/humanize-prose/references/author-voice-profile.md`
   - `skills/humanize-prose/references/patterns-en.md`
   - `skills/humanize-prose/references/patterns-zh.md`
   - `skills/humanize-prose/references/genre-playbooks.md`
   - `skills/humanize-prose/references/style-dna.md`
   - `skills/academic-originality/references/paraphrase-synthesis.md`
   - `skills/academic-originality/references/citation-integrity.md`
4. *(Bonus)* If your plan includes **Code Interpreter / Python**, you can also upload `skills/humanize-prose/scripts/stylometry_audit.py` and ask ChatGPT to run it (`--out before.json` / `--compare before.json`) on your draft!

---

## Quick Usage Tips

- Tell the assistant your **genre** (`academic`, `report`, or `literary`) and whether you want a **review first** or a **direct rewrite**.
- For English academic writing, it defaults to **Plain / ESL-friendly academic English** (clear scholarly prose without obscure GRE/C2 show-off words). Say `"use formal journal register"` if you want C1–C2 journal prose.
- For Chinese academic papers, say `"按中文学术论文标准做局部去模板化润色/重构，去叠甲并保留严谨学术语体"` to avoid casual dumbing-down and full-paragraph rewrite rebound.
- To match your own natural voice (or align with a target journal), paste 2–3 human-written sample paragraphs and say `"先提取 Style DNA 再改写"`.

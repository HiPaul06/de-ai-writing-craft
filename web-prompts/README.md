# Gemini App (Mac / Web) & Web Chatbot Setup (ChatGPT / Claude Web)

If you are using **Gemini App (Mac or Web)**, you can import the native `SKILL.md` packages directly via **`Customize > Skills`** without pasting prompts manually. For **ChatGPT Web** and **Claude Web** (which cannot scan local Agent skill directories), you can get ~90% of the same workflow in 30 seconds via a Custom GPT or Project.

---

## Option A: Gemini App (Mac / Web — Native `SKILL.md` Skills, Recommended)

Gemini has upgraded legacy Gems to open-standard **Skills** (`SKILL.md` + `references/` + `scripts/`):

1. Download the pre-packaged single-skill ZIP files from [GitHub Releases](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest):
   - [`humanize-prose.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose.zip)
   - [`academic-originality.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/academic-originality.zip)
   *(Or zip `skills/humanize-prose/` and `skills/academic-originality/` yourself so `SKILL.md` sits directly at the ZIP root.)*
2. Open **Gemini** (Web or Mac app) → menu → **`Customize` → `Skills`** → **Create / Upload** and upload each `.zip` archive (or folder).
3. In any chat, invoke a skill manually with `/` or `@`, or let Gemini auto-activate it based on your request.
4. *(Mac Gemini App + Antigravity mode)*: If you switch to the built-in Antigravity mode, install the full repository in one sentence using the main README instead.

> **Fallback (legacy Gems UI or manual prompt):** If your workspace account still displays the older **Gems** manager, create a new Gem, paste [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into **Instructions**, and attach the reference `.md` files listed under Option B.

## Option B: ChatGPT Web (Custom GPT or Project)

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

## Option C: Claude Web (Claude Project)

1. Open **Claude** → **Projects** → **New Project**.
2. Paste [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into **Project instructions**.
3. Upload the reference `.md` files above into **Project knowledge**.

---

## Quick Usage Tips

- Tell the assistant your **genre** (`academic`, `report`, or `literary`) and whether you want a **review first** or a **direct rewrite**.
- For English academic writing, it defaults to **Plain / ESL-friendly academic English** (clear scholarly prose without obscure GRE/C2 show-off words). Say `"use formal journal register"` if you want C1–C2 journal prose.
- For Chinese academic papers, say `"按中文学术论文标准做局部去模板化润色/重构，去叠甲并保留严谨学术语体"` to avoid casual dumbing-down and full-paragraph rewrite rebound.
- To match your own natural voice (or align with a target journal), paste 2–3 human-written sample paragraphs and say `"先提取 Style DNA 再改写"`.

# Web Chatbot Setup (ChatGPT Web / Gemini Web / Claude Web)

Web chat interfaces cannot automatically install local Agent skills or execute local Python scripts directly, **but you can get ~90% of the same writing workflow in 30 seconds** by loading the standalone prompt and reference files into a Custom GPT, Gem, or Project.

---

## Option A: ChatGPT Web (Custom GPT or Project)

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

## Option B: Gemini Web (Gem)

1. Open **Gemini** → **Gem manager** → **New Gem**.
2. Paste [`writing-craft-web-prompt.md`](./writing-craft-web-prompt.md) into **Instructions**.
3. Attach the reference `.md` files above under **Knowledge** (if available in your tier).
4. Start any new chat inside that Gem whenever you need prose polishing, Chinese/English academic de-AI & anti-defensive rewriting, Style DNA extraction, or similarity/citation review.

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

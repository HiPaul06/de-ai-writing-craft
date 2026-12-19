<p align="center">
  <img src="./assets/logo.svg" alt="Writing Craft Logo" width="84" height="84" />
</p>

<h1 align="center">解決高 AI 率 · 去 AI 味 · 反防禦性寫作（去疊甲）· 中英學術合規改寫套件</h1>

<p align="center">
  <a href="./README.md">English</a> | <a href="./README.zh-CN.md">简体中文</a> | <strong>繁體中文</strong>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" /></a>
  <a href="./plugin.json"><img src="https://img.shields.io/badge/Version-4.0.0-teal.svg" alt="Version 4.0.0" /></a>
</p>

一套專為主流 **AI Agents**（Antigravity／Claude Code／Codex／Cursor／Gemini CLI）與支援 **Skills 的網頁／桌面應用**（Claude、Gemini、ChatGPT）打造的中英雙語自然寫作套件。全套按五路文體嚴格隔離（`en-coursework`／`academic`／`report`／`literary`／`narrative`），兼顧中英學術去 AI 腔、反防禦性寫作（去疊甲）、英文課程作業直出與學術原創性審計。隨附 **100% 離線雙語 Python 審計腳本**（支援 GB18030、單換行 `.txt`、講義回聲比對與批次掃描），並提供無原生 Skills 時的備用提示詞。

---

## 為什麼需要這個套件？

市面上多數「降 AI 味 / 降重」工具常踩進四個陷阱。機械同義詞替換會把專業術語改得支離破碎；偽參差改寫把順暢句子硬拆成四五個字的短句裝自然；單檔潤飾提示詞不分文體，甚至擅自補寫原文沒有的事實；盲目追求表面統計指標則會寫出高頻重複詞與生硬被動句。

**Writing Craft** 將**「因果完整、雙向資訊守恆、連貫順口與真實讀者視角」**置於所有負面禁令之上。主 `SKILL.md` 保持精簡並按需載入專章，配備**短摘要因果保護鎖（`<= 400 字 / 250 詞`）**、**起稿／審稿兩階段解耦**、**英文課程作業四段流程（`en-coursework`）**與**三檔語域校準（`everyday` 日常平實／`plain` 預設清晰／`formal` 高階學術）**：
1. **結構級去 AI 味（中英對等）、英文課程作業成文、真人初稿保手跡與敘事模組**：
   - **語感優先鐵律、情境判準與短摘要保護**：將模式清單視為情境線索而非機械禁詞表，單段或 `<= 400 字 / 250 詞` 摘要暫停長文連詞剪裁與話題跳轉規則，禁止電報體壓縮。同步破除 PR 骨架殘留、文件元敘事、四拍外交平衡體、無端開 1-2-3 藥方、繁體正文滲入大陸公文虛詞及強行短句的矯枉過正，支援 `everyday`、`plain`、`formal` 三檔語域。
   - **編輯契約與四任務分軌（五路文體通用）**：內建防指令注入邊界、100% 事實守恆（改稿絕不擅添外部事實、直接引語逐字保護）、4 檔編輯範圍、零改動合法（No-Op）與 ≤2 輪打磨封頂；明確區分**真人初稿輕潤飾**、**AI 草稿外科手術**、**從零起稿材料門禁**與按需載入的**互動式修訂模式（`revision-mode.md`）**。
   - **英文（課程作業 `en-coursework` + 學術報告 `plain / formal`）**：獨立的 **`en-coursework`** 四段流程可將題目、評分標準與講義資料直接轉化為自然得體的 `B ~ A-` 大學作業（涵蓋提案信函、營運簡報、科學機理、文史細讀與社會議論 5 類文體，杜絕四段式套殼複製與刷指標造詞）；研究論文與工程報告採 `patterns-en.md` 消除假對比、同義詞輪換、句式同構與前置 `-ing` 連環。
   - **中文（學術 + 通用 + 敘事對白）**：涵蓋通用去 AI 味（含雙音節虛動詞殼與連詞意合檢測）、**中文碩博論文／期刊高風險模板**（三段式因果滑梯、學術套殼、主位固化、文獻回顧點名含 GB/T 7714 與 `[^1]` 註腳、低資訊熵空話段、語域偽裝逃逸與局部拆解防反彈），以及僅於小說／對白／特寫載入的 **`narrative-dialogue.md`**，自動跟隨簡體（`“”`）或繁體（`「」`／`『』`）。
2. **中英雙語反防禦性寫作（Anti-Defensive Writing / 去疊甲）**：
   - 落實四大支柱：**論斷前置（守住摘要「問題 → 本文方法 → 實測結果」自然結構與成果歸屬）**、**正向界定範圍**、**研究限制歸位專節（篇章解耦）**與**雙向資訊守恆**；離線腳本在 `## Limitations` / `## 局限性` 與巢狀子標題內 0 誤報，亦不誤傷正常實證因果句（`這表明…` / `These results show…`）。
3. **正向 Style DNA 風格基因抽取（語體遷移 ≠ 照搬他題骨架）**：
   - 支援匯入 2–5 篇親筆撰寫的文章或目標期刊範文，抽取 8 維度可重複使用的 Style DNA 卡片（僅存於單一專案指令檔，絕不污染全域規則、絕不照搬他題篇章模板）。
   - 為散文、評論與技術備忘錄提供 4 檔去人名化文風預設（白描淡雅／智性直白／冷峻極簡／極客推演），**嚴格禁止套用於學術論文**。
4. **即時來源與 DOI 核驗、引文體例防火牆與 100% 離線審計**：
   - 絕不捏造數據、DOI、網址或文獻；內建 **即時全文與 DOI 一致性核查協議**（嚴禁搜索摘要定案、核驗 DOI 標題相符與撤稿標記、排查 HTTP 200 四重假可訪問與 Archive.org 借閱鎖、淘汰維基／百科、防講義回聲撞車、守住百分點／中位數／因果口徑、隔離 APA 7／MLA 9／Chicago／GB/T 7714 體例）。
   - 內建 `stylometry_audit.py` 僅使用 Python 標準函式庫，自動略過 YAML frontmatter、巢狀程式碼區塊、LaTeX 數學公式、直接引語區塊、註腳與圖表標題，支援中英自動辨識、`--out` 快照與 `--compare` 前後對比，零網路連線、絕不上傳未發表稿件。

---

## ✨ 改寫前後與離線對比範例

**中文學術摘要範例（資訊 100% 守恆，不口語降智）：**
- **改寫前（典型 AI 疊甲 + 因果滑梯 + 宏大開頭）：**
  > 隨著人工智慧技術的不斷發展，端側語音辨識已經成為不可或缺的一部分。儘管本研究存在資料集規模有限等諸多不足，但本文並非試圖徹底解決跨裝置泛化難題……本研究提出動態音訊分片方法，透過引入信噪比自適應門控機制，從而降低了無效靜音幀的重複計算，進而顯著提升了終端推理效率。在 4 GB 記憶體測試裝置上中位延遲從 620 ms 降至 445 ms（降幅 28.2%），WER 維持在 6.4%，充分說明了其至關重要性，為後續研究提供了有力支撐。不過，相關結論仍有待進一步驗證。
- **改寫後（直入問題、保留 `本文提出`、限制歸位專節）：**
  > 針對低資源終端上端側語音轉寫的計算排程問題，本文提出一種輕量化的動態音訊分片方法。該方法透過信噪比自適應門控機制減少無效靜音幀的重複計算，以提升終端推理效率。實驗顯示，在 4 GB 記憶體測試裝置上，該方法將端到端中位延遲由 620 ms 降至 445 ms（降幅 28.2%），同時將詞錯率（WER）維持在 6.4%。（跨裝置泛化邊界集中歸入 `## 局限性` 專節說明。）

**離線腳本 `--compare` 終端輸出示意：**
```text
=== BEFORE vs AFTER COMPARISON ===
Verdict: FAIL (AI 腔与结构模板特征较密集)  -->  PASS (中文表达自然)
Sentence CV: 0.44 -> 0.33 (-0.11) | Opener Diversity: 86.6% -> 100.0% (+13.4%)
  - Composite Risk Score        :  56 ->   0 (-56)
  - Defensive Writing           :   4 ->   0 (-4)
  - Causal Slides (因果滑梯)    :   1 ->   0 (-1)
  - Academic Shells (学术套壳)  :   4 ->   0 (-4)
  - Lit Roll-Call (综述点名)    :   1 ->   0 (-1)
```

---

## 🚀 安裝方式

### 方式 1：一句話交給你的 AI Agent（最推薦）

把下面這句話直接傳給**任意 AI Agent**（Antigravity／Claude Code／Codex／Cursor／Gemini CLI 等）。Agent 會自動依其自身目前版本的全域規範完成安裝，之後按需載入，日常寫程式不佔用上下文：

> 請幫我把 `https://github.com/HiPaul06/de-ai-writing-craft` 依你目前版本的全域規範安裝好（若支援 `plugin.json` 套件則整庫安裝為全域插件，否則將 `skills/` 底下的 `humanize-prose` 與 `academic-originality` 安裝至你的全域 skills 目錄），安裝後請確認這兩個 skill 已被正確辨識。

### 方式 2：指令列一鍵安裝

```bash
npx skills add HiPaul06/de-ai-writing-craft --global
```

---

## 🌐 Claude / Gemini / ChatGPT 網頁版與桌面端

前往 [Releases](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest) 下載單一技能壓縮檔，於聊天應用的 **Skills** 設定頁直接上傳啟用即可：

- **通用無腳本版（推薦，相容所有網頁與桌面端）**：上傳 [`humanize-prose.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose.zip) 與 [`academic-originality.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/academic-originality.zip)（100% 純 Markdown，不含任何 `.py` 腳本，不會觸發網頁安全攔截）。
- **Python 沙盒完整版（選用）**：若你的聊天環境開啟了程式碼執行沙盒且允許技能包內附腳本，可改上傳 [`humanize-prose-with-scripts.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose-with-scripts.zip)。
- **尚未開放原生 Skills 的帳號（備用方案）**：建立 **Project / Custom GPT / Gem**，將 [`web-prompts/writing-craft-web-prompt.md`](./web-prompts/writing-craft-web-prompt.md) 貼入系統指令即可，詳見 [`web-prompts/README.md`](./web-prompts/README.md)。

---

## 📦 專案結構

```text
de-ai-writing-craft/
├── plugin.json                                     # 套件清單
├── CHANGELOG.md                                    # 版本更新紀錄
├── README.md / README.zh-CN.md / README.zh-TW.md   # 英文／簡體中文／繁體中文說明文件
├── assets/logo.svg                                 # 套件圖示
├── scripts/
│   └── build_release_zips.py                       # 一鍵建置無腳本通用 ZIP 與含腳本完整 ZIP
├── skills/
│   ├── humanize-prose/                             # 中英雙語去 AI 味、課程作業、反防禦性寫作與 Style DNA
│   │   ├── SKILL.md                                # 語感鐵律、五路文體防火牆與四任務分軌
│   │   ├── references/
│   │   │   ├── author-voice-profile.md             # 可切換英文語域（student / plain / formal）
│   │   │   ├── en-coursework.md                    # 英文課程作業與論文四段式流程
│   │   │   ├── en-genre-blueprints.md              # 五類英文作業分文體藍圖（提案信/簡報/機理/文史/議論）
│   │   │   ├── fresh-critic-protocol.md            # Stage 4 獨立教授視角盲審與逐行排雷協議
│   │   │   ├── genre-playbooks.md                  # 學術 / 報告 / 文學非虛構 / 敘事小說四文體指南
│   │   │   ├── narrative-dialogue.md               # 按需載入的宏觀敘事骨架、場景與對白專項模組
│   │   │   ├── patterns-en.md                      # 英文 AI 寫作模式與反防禦性修復指南
│   │   │   ├── patterns-zh.md                      # 中文通用 + 中文學術論文專項指南（含繁中校對）
│   │   │   ├── revision-mode.md                    # 按需載入的互動式修訂模式（等義／猜的分級與撤銷）
│   │   │   └── style-dna.md                        # 8 維風格基因抽取器 + 4 檔非學術文風預設
│   │   └── scripts/
│   │       └── stylometry_audit.py                 # 100% 離線中英文體審計（plain/formal/student/academic/general/narrative）
│   └── academic-originality/                       # 學術查重自檢、合規改寫與引用審計
│       ├── SKILL.md                                # 四層原創性審計與「合書重構法」
│       └── references/
│           ├── paraphrase-synthesis.md             # 照搬 → 拼湊 → 合規改寫 → 多源綜合對照
│           └── citation-integrity.md               # 引用核查、Turnitin／知網／維普誤判排查指南
├── tests/
│   └── test_stylometry_audit.py                    # 零外部依賴 Python unittest 回歸與規範驗證
└── web-prompts/                                    # 網頁／桌面端 Skills 匯入指引與備用提示詞
    ├── README.md
    └── writing-craft-web-prompt.md
```

---

## 🔍 離線文體審計腳本用法

`stylometry_audit.py` 僅需 Python 3.8+ 標準函式庫（macOS／Linux 請用 `python3`，Windows 請用 `python`）。腳本支援 UTF-8／UTF-16/32 BOM／GB18030 `.txt` 編碼，自動辨識單換行 `.txt` 與 Markdown（`--layout auto|markdown|lines`），支援單檔或整個資料夾批次掃描。審計時會自動略過 YAML frontmatter、程式碼區塊、LaTeX 公式、直接引語區塊與圖表標題：

```bash
# 1. 自動偵測中英文（英文預設 plain 平實學術檔，中文預設 academic 學術專項檔）
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/draft.md

# 2. 切換語域檔位（英文課程作業／中文通用文章／中英文敘事小說與對白／英文正式期刊）
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/essay.md --lang en --profile student --source path/to/prompt.md
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/essay.md --lang zh --profile general
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/chapter.txt --lang zh --profile narrative
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/story.md --lang en --profile narrative
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/paper.md --lang en --profile formal

# 3. 僅審計指定章節區間，或批次掃描整個章節目錄
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/paper.md --start "## Abstract" --end "## References"
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/chapters/ --lang zh --profile narrative

# 4. 改前存檔 + 改後前後對比（使用 --out 可避免 Windows PowerShell 重新導向編碼問題）
python3 skills/humanize-prose/scripts/stylometry_audit.py draft_v1.md --out before.json
python3 skills/humanize-prose/scripts/stylometry_audit.py draft_v2.md --compare before.json

# 5. 執行內建單元測試與規範驗證
python3 -m unittest discover -s tests -v
```

> **Word (`.docx`)／LaTeX (`.tex`) 論文用法**：建議先用 Pandoc 轉成 Markdown 再執行離線審計（例如 `pandoc thesis.docx -t markdown -o thesis.md`）；腳本會自動排除 Markdown 內的 `$...$` 與 `$$...$$` 數學公式，但不直接解析原始 `.tex` 巨集指令。

---

## 🧩 最佳實務：如何為單一專案設定專屬規則而不污染全域？

請勿將特定課程、學校引用格式或個人專案術語寫入全域套件。當某個專案有專屬要求（或剛用 `style-dna.md` 抽取出個人／目標期刊的 Style DNA）時，在**該專案根目錄**建立專案指令檔（如 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md` 或 `.cursor/rules/`）即可：

```markdown
# Project Writing Overrides
- Referencing style: APA 7th (or Harvard / IEEE / GB/T 7714)
- Language & spelling: UK English / Traditional Chinese (HK or TW terminology)
- Preferred domain terms: Define acronyms on first use and keep product/API names consistent.
```

如此既能 100% 貼合當前專案需求，又絕不會干擾其他專案。

---

## ⚖️ 誠實邊界

- **文字自然 ≠ 保證通過商業 AI 偵測器**：完全由 LLM 從零生成的文本仍帶有模型詞元機率分布，本套件絕不承諾「0% Turnitin／GPTZero／知網／維普」，亦不提供任何規避偵測的作弊技巧。
- **離線審計 ≠ 閉源資料庫比對**：AI 審校可有效找出逐字照搬、拼湊改寫與引用缺漏，但無法存取 Turnitin／知網／萬方／維普閉源資料庫；正式送審前請透過學校官方管道預檢，切勿將未發表文稿上傳至來路不明的免費查重網站。

---

## 🙏 致謝

本專案的診斷維度與工作流程皆為獨立撰寫，並受到開源寫作社群與計算語言學公開研究的啟發，包括：
- Wikipedia *Signs of AI writing* 與開源社群中英文寫作專案（如 `blader/humanizer`、`op7418/Humanizer-zh`、`jiji262/humanizer-chinese`、`unslop-academic-writing` 與社群 Style DNA 探索）；
- 中英文 AIGC 語體特徵實證研究（包含 CCL / ACL / EMNLP 相關文體計量研究，以及 *Defensive Writing in GPT Models*, arXiv:2610.11355 等反防禦性寫作研究與開源實踐）。

本專案所有文件與腳本均為獨立重寫之開源實作，採 [MIT License](./LICENSE) 釋出。

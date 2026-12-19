<p align="center">
  <img src="./assets/logo.svg" alt="Writing Craft Logo" width="84" height="84" />
</p>

<h1 align="center">解决高 AI 率 · 去 AI 味 · 反防御性写作（去叠甲）· 中英学术合规改写套件</h1>

<p align="center">
  <a href="./README.md">English</a> | <strong>简体中文</strong> | <a href="./README.zh-TW.md">繁體中文</a>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" /></a>
  <a href="./plugin.json"><img src="https://img.shields.io/badge/Version-4.0.0-teal.svg" alt="Version 4.0.0" /></a>
</p>

一套面向主流 **AI Agents**（Antigravity / Claude Code / Codex / Cursor / Gemini CLI）与支持 **Skills 的桌面和网页应用**（Claude、Gemini、ChatGPT）的中英双语自然写作套件。全套按五路文体严格隔离（`en-coursework` / `academic` / `report` / `literary` / `narrative`），兼顾中英学术去 AI 腔、反防御性写作（去叠甲）、英文课程作业直出与学术原创性审计。仓库内置 **100% 离线双语 Python 审计脚本**（支持 GB18030、单换行 `.txt`、讲义回声比对与批量扫描），并附带无原生 Skills 时的兜底提示词。

---

## 为什么做这个套件？

市面上大多数“降 AI 味 / 降重”工具容易踩进四个坑。机械词表洗稿会把专业术语改坏；伪参差改写把顺畅句子硬砍成四五个词的短句装人味；单文件润色提示词不分文体，甚至擅自补造原文没有的事实；盲目刷表面统计指标则会写出高频复读词和畸形被动句。

**Writing Craft** 将**“因果完整、双向信息守恒、连贯顺口与真实读者视角”**置于一切负面禁令之上。主 `SKILL.md` 保持精悍并按需懒加载专章，配备**短摘要因果保护锁（`<= 400 字 / 250 词`）**、**起稿/审稿两阶段解耦**、**英文课程作业四段流水线（`en-coursework`）**与**三档语域校准（`everyday` 日常平实 / `plain` 默认清晰 / `formal` 高阶学术）**：
1. **结构级去 AI 味（中英对等）、英文课程作业成文、真人初稿保手迹与叙事模块**：
   - **语感优先铁律、上下文判据与短摘要保护**：将模式清单视为上下文线索而非死板禁词表，单段或 `<= 400 字 / 250 词` 摘要暂停长文连词剪裁与话题跳转规则，禁止电报体压缩。同步破除 PR 骨架残留、文档元叙事、四拍外交平衡体、无端开 1-2-3 药方、繁体正文渗入大陆公文虚词及强行短句的矫枉过正，支持 `everyday`、`plain`、`formal` 三档语域。
   - **编辑契约与四任务分轨（五路文体通用）**：内置防指令注入边界、100% 事实守恒（改稿绝不擅添外部事实、直接引语逐字保护）、4 档编辑范围、零改动合法（No-Op）与 ≤2 轮打磨封顶；显式区分**真人初稿轻润色**、**AI 草稿外科手术**、**从零起稿材料门禁**与按需加载的**交互式修订模式（`revision-mode.md`）**。
   - **英文（课程作业 `en-coursework` + 学术报告 `plain / formal`）**：独立的 **`en-coursework`** 四段工作流可将题目、评分标准与讲义资料直接转化为自然得体的 `B ~ A-` 大学作业（覆盖提案信函、运营简报、科学机理、文史细读与社会议论 5 类文体，杜绝四段式套壳克隆与刷指标造词）；研究论文与工程报告采用 `patterns-en.md` 消除假对比、同义词轮换、句式同构与前置 `-ing` 链。
   - **中文（学术 + 通用 + 叙事对白）**：覆盖通用去味（含双音节虚动词壳与连词意合检测）、**知网 / 维普 / 万方高危学术腔专项**（三段式因果滑梯、学术万能套壳、主位固化、综述点名含 GB/T 7714 与 `[^1]` 脚注、低信息熵空话段、语域伪装逃逸与局部拆解防反弹），以及仅在小说/对白/特写时加载的 **`narrative-dialogue.md`**，自动跟随简体（`“”`）或繁体（`「」`/`『』`）。
2. **中英双语反防御性写作（Anti-Defensive Writing / 去叠甲）**：
   - 落实四大支柱：**论断前置（守住摘要“问题 → 本文方法 → 实测结果”弧线与成果归属）**、**正向界定范围**、**局限性归位专节（篇章解耦）**与**双向信息守恒**；离线脚本在 `## Limitations` / `## 局限性` 及其嵌套子标题内 0 误报，也不误杀正常实证因果句（`这表明…` / `These results show…`）。
3. **正向 Style DNA 风格基因抽取（语体迁移 ≠ 照搬他题骨架）**：
   - 支持喂入 2–5 篇自写文章或目标期刊范文，抽取 8 维度可复用 Style DNA 卡片（仅存于单项目指令文件，绝不污染全局、绝不照搬他题篇章模板）。
   - 为随笔/观点/报告提供 4 档去人名化文风预设（白描淡雅 / 智性直白 / 冷峻极简 / 极客推演），**硬性禁止套用到学术论文**。
4. **实时来源与 DOI 核验、引文体例防火墙 & 100% 离线审计对比**：
   - 绝不编造数据、DOI、URL 或文献；内置 **实时全文与 DOI 一致性核查协议**（严禁搜索摘要定案、核验 DOI 标题匹配与撤稿标记、排查 HTTP 200 四重假可访问与 Archive.org 借阅锁、淘汰维基/百科、防讲义回声撞车、守住百分点/中位数/因果口径、隔离 APA 7 / MLA 9 / Chicago / GB/T 7714 体例）。
   - 内置 `stylometry_audit.py` 仅用 Python 标准库，自动忽略 YAML frontmatter、嵌套代码块、LaTeX 公式、直接引语块、脚注与图表标题，支持中英自动识别、`--out` 快照与 `--compare` 改前后对比，零网络请求、绝不上传未发表稿件。

---

## ✨ 实际改写与离线对比示例

**中文学术摘要示例（信息 100% 守恒，无口语降智）：**
- **Before（典型 AI 叠甲 + 因果滑梯 + 宏大开头）：**
  > 随着人工智能技术的不断发展，端侧语音识别已经成为不可或缺的一部分。尽管本研究存在数据集规模有限等诸多不足，但本文并非试图彻底解决跨设备泛化难题……本研究提出动态音频分片方法，通过引入信噪比自适应门控机制，从而降低了无效静音帧的重复计算，进而显著提升了终端推理效率。在 4 GB 内存测试设备上中位延迟从 620 ms 降至 445 ms（降幅 28.2%），WER 维持在 6.4%，充分说明了其至关重要性，为后续研究提供了有力支撑。不过，相关结论仍有待进一步验证。
- **After（直入问题、保留 `本文提出`、局限归位专节）：**
  > 针对低资源终端上端侧语音转写的计算调度问题，本文提出一种轻量化的动态音频分片方法。该方法通过信噪比自适应门控机制减少无效静音帧的重复计算，以提升终端推理效率。实验表明，在 4 GB 内存测试设备上，该方法将端到端中位延迟从 620 ms 降至 445 ms（降幅 28.2%），同时将词错率（WER）维持在 6.4%。（跨设备泛化边界集中归入 `## 局限性` 专节。）

**离线脚本 `--compare` 终端输出示意：**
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

## 🚀 安装方式

### 方式 1：一句话发给你的 AI Agent（最推荐）

把下面这句话直接发给**任意 AI Agent**（Antigravity / Claude Code / Codex / Cursor / Gemini CLI 等）。Agent 会自动查阅它自身当前版本的全局目录规范完成安装，之后按需触发，日常写代码不占上下文：

> 请帮我把 `https://github.com/HiPaul06/de-ai-writing-craft` 按你当前版本的全局规范安装好（若支持 `plugin.json` 插件包则整库安装为全局插件，否则将 `skills/` 下的 `humanize-prose` 与 `academic-originality` 安装到你的全局 skills 目录），装完请确认这两个 skill 已被识别。

### 方式 2：命令行一键安装

```bash
npx skills add HiPaul06/de-ai-writing-craft --global
```

---

## 🌐 Claude / Gemini / ChatGPT 网页版与桌面端

前往 [Releases](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest) 下载单技能压缩包，在聊天应用的 **Skills** 设置页直接上传开启即可：

- **通用无脚本版（推荐，适配所有网页与桌面端）**：上传 [`humanize-prose.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose.zip) 和 [`academic-originality.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/academic-originality.zip)（100% 纯 Markdown，不含任何 `.py` 脚本，不会触发网页安全拦截）。
- **Python 沙盒完整版（可选）**：若你的聊天端开启了代码执行沙盒且允许技能包内带脚本，可改传 [`humanize-prose-with-scripts.zip`](https://github.com/HiPaul06/de-ai-writing-craft/releases/latest/download/humanize-prose-with-scripts.zip)。
- **无原生 Skills 入口的账号（兜底方案）**：新建 **Project / Custom GPT / Gem**，把 [`web-prompts/writing-craft-web-prompt.md`](./web-prompts/writing-craft-web-prompt.md) 粘贴进指令栏即可，详见 [`web-prompts/README.md`](./web-prompts/README.md)。

---

## 📦 包含组件

```text
de-ai-writing-craft/
├── plugin.json                                     # 插件清单
├── CHANGELOG.md                                    # 版本更新日志
├── README.md / README.zh-CN.md / README.zh-TW.md   # 英文／简体中文／繁体中文说明
├── assets/logo.svg                                 # 插件图标
├── scripts/
│   └── build_release_zips.py                       # 一键构建无脚本通用 ZIP 与含脚本完整 ZIP
├── skills/
│   ├── humanize-prose/                             # 中英双语去 AI 味、课程作业、反防御性写作与 Style DNA
│   │   ├── SKILL.md                                # 语感铁律、五路文体防火墙与四任务分轨
│   │   ├── references/
│   │   │   ├── author-voice-profile.md             # 可切换英文语域（student / plain / formal）
│   │   │   ├── en-coursework.md                    # 英文课程作业与论文四段式工作流
│   │   │   ├── en-genre-blueprints.md              # 五类英文作业分文体蓝图（提案信/简报/机理/文史/议论）
│   │   │   ├── fresh-critic-protocol.md            # Stage 4 独立教授视角盲审与逐行排雷协议
│   │   │   ├── genre-playbooks.md                  # 学术 / 报告 / 文学非虚构 / 叙事小说四文体指南
│   │   │   ├── narrative-dialogue.md               # 按需加载的宏观叙事骨架、场景与对白专项模块
│   │   │   ├── patterns-en.md                      # 英文 AI 写作模式与反防御性修复指南
│   │   │   ├── patterns-zh.md                      # 中文通用 + 中文学术论文（知网/维普）专项指南
│   │   │   ├── revision-mode.md                    # 按需加载的交互式修订模式（等义/猜的分级与撤销）
│   │   │   └── style-dna.md                        # 8 维风格基因抽取器 + 4 档非学术文风预设
│   │   └── scripts/
│   │       └── stylometry_audit.py                 # 100% 离线中英文体审计（plain/formal/student/academic/general/narrative）
│   └── academic-originality/                       # 学术查重自检、合规改写与引用审计
│       ├── SKILL.md                                # 四层原创性审计与“合书重构法”
│       └── references/
│           ├── paraphrase-synthesis.md             # 照搬 → 拼凑 → 合规改写 → 多源综合对照
│           └── citation-integrity.md               # 引用核查、Turnitin/知网/维普报告解读与防误判
├── tests/
│   └── test_stylometry_audit.py                    # 零依赖 Python unittest 回归与规范校验套件
└── web-prompts/                                    # 网页/桌面端 Skills 导入指引与兜底提示词
    ├── README.md
    └── writing-craft-web-prompt.md
```

---

## 🔍 离线文体审计脚本用法

`stylometry_audit.py` 零第三方依赖（Python 3.8+；macOS/Linux 用 `python3`，Windows 用 `python`）。脚本支持 UTF-8 / UTF-16/32 BOM / GB18030 `.txt` 编码，自动识别单换行 `.txt` 与 Markdown（`--layout auto|markdown|lines`），支持单文件或整目录批量扫描。审计时会自动跳过 YAML frontmatter、代码块、LaTeX 公式、直接引语块与图表标题：

```bash
# 1. 自动识别中英文（英文默认 plain 平实学术档，中文默认 academic 学术专项档）
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/draft.md

# 2. 切换档位（英文课程作业 / 中文通用 / 中英文叙事小说与对白 / 英文正式期刊）
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/essay.md --lang en --profile student --source path/to/prompt.md
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/essay.md --lang zh --profile general
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/chapter.txt --lang zh --profile narrative
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/story.md --lang en --profile narrative
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/paper.md --lang en --profile formal

# 3. 仅审计指定章节区间，或对整个章节目录做批量扫描
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/paper.md --start "## Abstract" --end "## References"
python3 skills/humanize-prose/scripts/stylometry_audit.py path/to/chapters/ --lang zh --profile narrative

# 4. 改前存档 + 改后前后对比（使用 --out 避免 Windows PowerShell 重定向编码问题）
python3 skills/humanize-prose/scripts/stylometry_audit.py draft_v1.md --out before.json
python3 skills/humanize-prose/scripts/stylometry_audit.py draft_v2.md --compare before.json

# 5. 运行仓库自带单元测试与规范校验
python3 -m unittest discover -s tests -v
```

> **Word (`.docx`) / LaTeX (`.tex`) 论文用法**：先用 Pandoc 转为 Markdown 再运行离线审计（如 `pandoc thesis.docx -t markdown -o thesis.md`）；脚本会自动过滤 Markdown 内的 `$...$` / `$$...$$` 数学公式，但不直接解析原始 `.tex` 宏指令。

---

## 🧩 最佳实践：如何为单个项目加专属要求而不污染全局？

不要把具体课程、学校引用格式或个人专案词汇写进全局插件。遇到特定项目要求（或用 `style-dna.md` 提取了个人/目标期刊的 Style DNA）时，在**该项目根目录**新建项目级指令文件（如 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md` 或 `.cursor/rules/`）：

```markdown
# Project Writing Overrides
- Referencing style: APA 7th (or Harvard / IEEE / GB/T 7714)
- Language & spelling: UK English / Traditional Chinese (HK terminology)
- Preferred domain terms: Define acronyms on first use and keep product/API names consistent.
```

这样既能 100% 贴合当前项目要求，又绝不会影响你的其他专案。

---

## ⚖️ 诚实边界

- **自然可读 ≠ 保证通过商业 AI 检测器**：纯 LLM 从零生成的文本仍带有模型词元概率分布，本套件不承诺“0% Turnitin/GPTZero/知网/维普”，也绝不提供绕过检测的作弊手法。
- **离线查重 ≠ 闭源数据库比对**：AI 审校可以发现逐字照搬、拼凑改写与引用缺漏，但无法访问 Turnitin / 知网 / 万方 / 维普闭源库，请通过学校官方渠道预检，切勿将未发表论文上传至来历不明的免费查重网站。

---

## 🙏 致谢

本项目的诊断维度与设计理念独立编写，并受到开源写作社区与计算语言学界公开研究的启发，包括：
- Wikipedia *Signs of AI writing* 及开源社区中文/英文写作项目（如 `blader/humanizer`、`op7418/Humanizer-zh`、`jiji262/humanizer-chinese`、`unslop-academic-writing` 及社区 Style DNA / 学术润色探索）；
- 中文与英文 AIGC 语体特征实证研究（包括 CCL / ACL / EMNLP 相关文体计量研究，以及 *Defensive Writing in GPT Models*, arXiv:2610.11355 等反防御性写作研究与开源实践）。

本仓库全部文档与脚本均为独立重写的开源实现，采用 [MIT License](./LICENSE) 发布。

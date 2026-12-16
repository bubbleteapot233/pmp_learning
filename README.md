# PMP Learning - 每日备考教练 Skill

PMP（项目管理专业人士）认证备考的每日学习助手。知识库已按《PMBOK® 指南（第八版）》（©2025 PMI）更新。这是一份通用的 AI Agent 指令文档，在 Qoder、WorkBuddy、Cursor、Claude Code、ChatGPT、Claude、Coze、Dify、飞书 Aily 等平台上都能用。

## 想在网页上学习和答题？

[下载 ZIP](https://github.com/bubbleteapot233/pmp_learning/archive/refs/heads/main.zip) → 解压 → 用桌面 Chrome 或 Edge 打开 `pilot/PMP.html`。首次选择「新建独立档案」，在私人文件夹创建 `My_PMP.json`。之后自动记录学习进度，换版本可选回同一文件。浏览器权限受限时支持手动备份。

[网页内测版说明](pilot/README.md) · [学习范围和题库说明](pilot/AUDIT.md)

网页通过复制粘贴和你的 AI 协作，提供四阶段计划、三题练习、复盘及 12 道内置原创题。需要能按要求输出 JSON 的 AI。网页档案与下方对话版的 `pmp_progress.json` 分开使用。只想用原版 Skill 可继续按下方说明安装。

## 先回答两个问题

### 1. 用户怎么收到学习内容？要配置飞书吗？

**不需要配置飞书。默认就在 AI 对话窗口里收到**：AI 的回复就是当天的知识点、案例和练习题。只要你能和 AI 对话，就能用这个 Skill。

| 接收方式 | 需要配置什么 | 什么时候用 |
|---------|-------------|-----------|
| **对话内输出（默认）** | 什么都不用配 | 所有 AI 助手，新手首选 |
| 保存为本地文件 | 无，AI 有文件写入权限即可 | 留档、打印、离线复习 |
| 飞书私聊（lark-cli） | 安装并登录 lark-cli，设置环境变量 `FEISHU_USER_ID` | 每天定时在飞书收到内容 |
| 飞书群机器人（Webhook） | 创建群机器人，设置环境变量 `FEISHU_WEBHOOK_URL` | 团队共同备考 |
| 钉钉 / 企微机器人 | 对应平台 Webhook URL | 已在用对应 IM |

飞书推送只在你想"每天定时在手机 IM 里收到消息"时才需要配置，步骤见 [references/platform-setup.md](references/platform-setup.md) 第五节。

### 2. 哪些平台可以用？Qoder 能适配吗？

能适配 Qoder。所有平台按安装方式分三类：

| 平台类型 | 代表平台 | 安装方式 | 消息在哪收到 |
|---------|---------|---------|-------------|
| **支持 skill 目录的 Agent** | Qoder | 复制到 `~/.qoder/skills/pmp-learning/` 或项目 `.qoder/skills/pmp-learning/`，用 `/pmp-learning` 或自然语言触发 | 对话内 |
| **其他本地 Agent** | WorkBuddy、Cursor、Claude Code、Cline | 把 Skill 文件夹放进工作区，对话中让 AI 先读 `SKILL.md` | 对话内 |
| **对话式 AI** | ChatGPT、Claude、Gemini、Kimi、豆包 | 上传 `SKILL.md`、`references/`、`templates/` 作为项目文件或附件 | 对话内 |
| **自动化平台** | Coze、Dify、飞书 Aily、QoderWork | Bot/Workflow 写入 `SKILL.md`，配定时触发器和输出节点 | 平台消息或飞书卡片 |

各平台详细步骤见 [references/platform-setup.md](references/platform-setup.md)。

## 3 步开始（AI 新手版）

1. **加载 Skill**：Qoder 按下方"Qoder 安装步骤"操作；其他平台按"其他平台怎么用"操作。
2. **说一句话**：对 AI 说 `我是 AI 新手，帮我开始 PMP 备考，考试日期是 <YYYY-MM-DD>`（例如 2027-03-13）。没有学习计划、没有进度文件、没有配置飞书推送都可以；考试日期还没定也可以，直接说"先开始，考试日期还没定"。
3. **每天继续**：说 `今日 PMP` 获取当天内容；学完后回复 `学完了`、`今天没学` 或 `做了 A 题错 N 题，薄弱点在 XX`。

**AI 会自动完成的事项**：
- 在学习目录（默认是当前工作区）创建 `pmp_progress.json`；
- 没有学习计划时，用 `templates/study-plan-template.md` 生成 `PMP_Study_Plan.md`；
- 默认直接在对话中输出学习内容，不需要先配置 lark-cli 或 Webhook；
- 每期内容结尾附 3 个反馈选项，直接复制回复即可。

## Qoder 安装步骤

1. 把仓库里的 `pmp_learning` 文件夹复制到 `~/.qoder/skills/pmp-learning/`（Windows 为 `C:\Users\<用户名>\.qoder\skills\pmp-learning\`）。**目标文件夹名用连字符 `pmp-learning`**，与 `SKILL.md` 的 `name` 字段保持一致。

```bash
# Git Bash / macOS / Linux
mkdir -p ~/.qoder/skills
cp -r pmp_learning ~/.qoder/skills/pmp-learning
```

```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$HOME\.qoder\skills" | Out-Null
Copy-Item -Recurse -Force ".\pmp_learning" "$HOME\.qoder\skills\pmp-learning"
```

2. 用 Qoder 打开一个**学习目录**（新建空文件夹也可以）作为工作区。
3. 在对话中输入 `/pmp-learning` 调用技能，或直接说"我是 AI 新手，帮我开始 PMP 备考，考试日期是 <YYYY-MM-DD>"。
4. AI 会在工作区自动创建 `pmp_progress.json` 和 `PMP_Study_Plan.md`，并在对话里输出 Day 1 内容。之后每天说"今日 PMP"即可。

如果对话没有触发技能，重启会话或重新打开工作区后再试，或直接输入 `/pmp-learning`。默认在对话面板收到内容；Qoder 如提供定时任务功能，可以把 `SKILL.md` 里的通用 Prompt 配成每日定时任务，消息仍发到对话面板，或按需配置飞书推送。

## 其他平台怎么用

### WorkBuddy、Cursor、Claude Code 等本地 Agent

1. 把整个 `pmp_learning` 文件夹放进工作区（文件夹名任意，例如 `pmp-learning/`）。
2. 打开学习目录。
3. 在对话里说：`请先阅读 pmp-learning/SKILL.md，然后带我备考 PMP，考试日期是 <YYYY-MM-DD>`。
4. 平台支持常驻指令或项目规则时，把 `SKILL.md` 设为常驻指令，之后直接说"今日 PMP"。

### ChatGPT、Claude、Kimi 等对话式 AI

1. 新建项目或对话，上传 `SKILL.md`、`references/exam-config.json`、`references/pmp-knowledge-map.md`、`references/eco-2026.md`、`references/progress-schema.md`、`templates/study-plan-template.md`、`templates/progress-init-template.json`。
2. 说"我是 AI 新手，帮我开始 PMP 备考，考试日期是 <YYYY-MM-DD>"；考试日期还没定就省略日期这一句。
3. 平台不能写本地文件时，每期结束前对 AI 说"把更新后的 pmp_progress.json 完整输出给我"，复制保存，下次对话贴回或上传。

### Coze、Dify、飞书 Aily、QoderWork 等自动化平台

1. 新建 Bot 或 Workflow，把 `SKILL.md` 写入系统提示词或知识库，`references/`、`templates/` 作为知识文件。
2. 配置定时触发器（如每天 07:00），输出节点选平台消息或 HTTP 请求节点（飞书 Webhook）。

## 功能特点

- **平台通用**：Qoder、WorkBuddy、ChatGPT、Claude、Cursor、Coze、Dify 等都能用；默认对话内输出，不绑定任何平台
- **零配置起步**：缺少计划文件、进度文件或推送配置时自动补齐；考试日期未定时也可直接开始
- **第八版知识覆盖**：3个思维维度 + 6项原则 + 7个绩效域 + 5个关注领域 + 40个非规定性过程 + 裁剪 + 价值交付系统 + 附录（PMO、人工智能、采购）
- **考试内容齐全**：敏捷（Scrum/Kanban/Lean/XP/SAFe）、混合方法、2026 版 ECO 三大领域 26 项任务（人员 33% / 过程 41% / 业务环境 26%）、PMI 道德规范、必背公式、Mindset 10条
- **智能节奏**：根据完成情况自动调整（补课、超前、考前模式）
- **备考时间由你定**：以你主动提出的考试日期为准，未定日期时按常规路线推进；中途说"考试改到 X 日"，AI 会重算倒计时并按剩余天数重排未完成主题，不需要重新开始
- **进度追踪**：自动维护进度文件，把已推送、已学习、已作答和已掌握分开记录；推送内容只记为已推送，你回复"学完了"或做题后状态才会变更
- **题目来源标注**：每道练习题标注来源（默认"AI 自编模拟题"）、ECO 领域与任务、难度和 Mindset 依据；不把自编题冒充实题，不承诺通过率
- **考试口径统一**：考试参数集中存放在 `references/exam-config.json`（ECO 2026 权重、题量、时长、题型、方法分布），教程、模板和题目配比都引用同一份数据

## 文件结构

```
pmp_learning/
├── SKILL.md                          # Skill 核心指令（AI 读取此文件）
├── README.md                         # 本文件（人类阅读）
├── references/
│   ├── exam-config.json              # 考试参数唯一来源（ECO 版本、权重、题量、时长、通过线口径）
│   ├── progress-schema.md            # 进度文件 JSON Schema（v3，四层状态与题目来源）及旧版迁移规则
│   ├── pmp-knowledge-map.md          # PMP 知识体系全景图（第八版 + ECO 2026 概要）
│   ├── eco-2026.md                   # 2026 版考试内容大纲（ECO）：参数、26 项任务与驱动因素
│   └── platform-setup.md             # 各平台安装、消息接收与 IM 推送代码
├── templates/
│   ├── progress-init-template.json   # 进度文件初始化模板（schema_version 3）
│   └── study-plan-template.md        # 学习计划模板（第八版默认路线）
└── scripts/
    └── check_exam_config.py          # 维护用校验脚本：检查考试配置与文档数值是否一致
```

维护者在修改考试参数后可运行 `python scripts/check_exam_config.py`，检查配置内部一致性和文档中的关键数值是否同步。

## 手动准备文件（可以跳过）

有现成的学习计划最好：准备一份 HTML / Markdown / JSON 格式的 PMP 学习计划，放进学习目录。
没有也没关系，AI 会用 `templates/study-plan-template.md` 生成 `PMP_Study_Plan.md`，进度文件也会自动创建。

如需手动初始化进度文件，复制 `templates/progress-init-template.json` 为 `pmp_progress.json`，至少填入：

- `start_date` — 备考开始日期
- `exam_date` — 考试日期（由用户主动提供，暂时没有就留空，按常规模式推进）
- `next_topics` — 第一天的学习主题

## 新手常见问题

**要配置飞书吗？**
不用。默认学习内容就在 AI 对话里；只有想每天定时在飞书/钉钉/企微收到消息时才需要配置。

**Qoder 能用吗？**
能。复制到 `~/.qoder/skills/pmp-learning/`（注意用连字符），打开学习目录作为工作区，说"开始 PMP 备考"或输入 `/pmp-learning`。

**WorkBuddy、ChatGPT、Claude 能用吗？**
都能。本地 Agent 把 Skill 文件夹放进工作区并让 AI 先读 `SKILL.md`；对话式 AI 上传文件即可。详见 `references/platform-setup.md`。

**我没有任何计划文件、进度文件，可以用吗？**
可以。对 AI 说"帮我开始 PMP 备考"，AI 会自动创建 `pmp_progress.json`，并用内置模板生成 `PMP_Study_Plan.md`。

**进度存在哪里？换电脑或换平台怎么办？**
进度保存在学习目录的 `pmp_progress.json`。把 `pmp_progress.json` 和 `PMP_Study_Plan.md` 复制到新环境即可接着学。

**考试日期以谁为准？中途能改吗？**
考试日期只以你主动提出的为准，Skill 不预设也不替你假设。没定日期时按 10 周常规路线推进，不会反复追问。随时对 AI 说"考试定在 2027-03-13""考试改到 2027-04-17"或"考试还没定"，AI 会更新 `exam_date`、重算倒计时，按剩余天数压缩或拉伸各阶段，重排未完成主题，并同步改写 `PMP_Study_Plan.md`；已完成的记录保持不动。

**2026 版考试大纲改了什么？**
PMI《PMP® 考试内容大纲（ECO）— 2026 年》于 2026 年 7 月起生效：领域权重调整为人员 33%、过程 41%、业务环境 26%（旧版为 42%/50%/8%）；任务由 32 项精简为 26 项（人员 8、过程 10、业务环境 8）；考试时长由 230 分钟改为 240 分钟，170 道计分加 10 道预备题；约 40% 题目为预测型方法，60% 为适应型/敏捷型与混合型（旧版约 50%/50%）；新增案例或场景题、基于图形的问题，任务驱动因素纳入人工智能、可持续性、治理、合规、变革管理等内容。26 项任务与驱动因素全文见 [references/eco-2026.md](references/eco-2026.md)。

**我的信息会被发送到外部吗？**
学习内容和进度文件保存在本地学习目录；只有你主动配置的推送通道（如飞书机器人）会收到消息。不要把 Token、API Key 写进文件，使用环境变量配置。

**AI 推送了内容，就算我学完了吗？**
不算。推送后进度文件里只记为 `pushed`（已推送），主题进入 `pending_confirm`；你回复"学完了"后才会变成 `completed` 并计入已完成主题。同样，AI 生成了 15 道题不代表你做了 15 道题，只有你提交答案或报告"做了 A 题错 N 题"后才计入作答题数。

**题目是 PMI 真题吗？**
不是。练习题默认由 AI 根据教材和 ECO 任务编写，标注为"AI 自编模拟题"，并注明对应的 ECO 领域、任务、难度和 Mindset 依据；教材或 ECO 原文题、你提供的题、PMI 官方样题会按实际来源单独标注。AI 不会把自编题说成真题，也不会预测通过率或承诺保过。

**旧版进度文件还能用吗？**
能。旧版把"推送"自动记成了"完成"，升级后这些记录会被标记为待确认（`confirmation: legacy_auto`、`status: unknown`），你告诉 AI 已经学完的 Day 序号即可补录为已完成。

## 通用 Prompt 模板

平台不支持加载 Skill 文件时，可用以下 Prompt 启动。

新手一句话版（不需要提前准备任何文件）：

```
你是我的 PMP 备考教练，基于 PMBOK 第8版教材和 PMI 2026 版考试内容大纲（ECO）带我每天学习。请先检查当前目录有没有 pmp_progress.json 和学习计划文件，没有就按 skill 里的模板自动创建；然后先问我考试日期（我暂时不提供就按常规模式开始，之后可随时修改），再输出 Day 1 的学习内容（知识要点、案例、10-15道带来源标注的练习题和解析），并在结尾给出"学完了 / 今天没学 / 做了 A 题错 N 题"三个回复选项。
```

标准版（按文件名和目录可直接替换）：

```
你是一个PMP备考教练，正在使用 pmp-learning skill。工作目录是 <学习目录>。
请先阅读以下文件：
- 进度文件：pmp_progress.json
- 学习计划：PMP_Study_Plan.md

然后执行每日学习任务推送：
1. 根据进度、exam_date 和距考试天数确定今天的学习主题
2. 生成知识要点详解、实际项目案例、10-15道练习题
3. 默认直接在对话中输出；仅当我已配置推送通道时才用对应通道发送
4. 更新进度文件
5. 如我提到新的考试日期，更新 exam_date 并按 skill 的排期规则重排未完成主题和学习计划
```

## 前置依赖

- **任意 AI 助手** — 具备对话能力；有文件读写能力可以自动维护进度，纯对话平台也能用
- **学习计划文件 + 进度文件** — 可选，缺失时自动生成
- **消息推送工具**（可选） — lark-cli / 飞书 Webhook / 钉钉 / 企微；不需要则直接在对话中输出

## 学习路线参考

| 阶段 | 时间 | 重点 |
|------|------|------|
| Phase 1 知识输入 | Week 1-4 | 6原则（含3思维维度）→ 7绩效域与40过程 → 裁剪与附录 → 敏捷 → 混合 → 伦理 |
| Phase 2 整合强化 | Week 5-6 | ECO 2026 三大领域 26 项任务逐条精读 + Mindset + 开始做题 |
| Phase 3 刷题冲刺 | Week 7-9 | 全真模拟 180题 / 240分钟 × 2次 + 错题分析 |
| Phase 4 考前调整 | Final Week | 公式速记 + Mindset + 轻量保持 |

阶段划分与周次沿用原学习方案，Phase 1 的知识点名称按第八版教材口径标注，考试内容和权重按 2026 版 ECO 标注。上表是用户未提供考试日期时的常规节奏；用户给出考试日期后，AI 按剩余天数压缩或拉伸各阶段。逐日主题见 `templates/study-plan-template.md`。

## 2026 版考试大纲（ECO）主要变化

PMI 于 2026 年 7 月启用新版 PMP 考试内容大纲（[官方中文版 PDF](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/new-pmp-examination-content-outline-2026.pdf?rev=9431f3adb95e430ab792c68fb4cfd223&la=zh-cn)）：

| 维度 | 2020 版 | 2026 版 |
|------|---------|---------|
| 领域权重 | 1. 人员 42%；2. 过程 50%；3. 商业 8% | 1. 人员 33%；2. 过程 41%；3. 业务环境 26% |
| 任务数量 | 32 项（14/14/4） | 26 项（人员 8、过程 10、业务环境 8） |
| 方法分布 | 约 50% 预测型，50% 敏捷/混合 | 约 40% 预测型，60% 敏捷/混合 |
| 考试时长 | 230 分钟 | 240 分钟，2 次休息各 10 分钟 |
| 计分题 | 175 道计分 + 5 道预备题 | 170 道计分 + 10 道预备题 |
| 新增题型 | 单项选择、多项选择为主 | 新增案例或场景题、基于图形的问题；机考另有增强匹配、点选题、匹配题、下拉列表题 |

完整 26 项任务、驱动因素和备考建议见 [references/eco-2026.md](references/eco-2026.md)。

## 第七版到第八版的主要变化

| 维度 | 第七版 | 第八版 |
|------|--------|--------|
| 原则 | 12条原则 | 3个思维维度 + 6项原则 |
| 绩效域 | 8个绩效域 | 7个绩效域：治理、范围（含质量）、进度、财务、利益相关方、资源、风险 |
| 过程 | 49个过程，按10大知识领域和5大过程组组织 | 40个非规定性过程，嵌入7个绩效域，附 ITTO |
| 过程组 | 5大过程组 | 以5个"关注领域"回归：启动、规划、执行、监控、收尾 |

完整对照与知识点细节见 `references/pmp-knowledge-map.md`。

## 许可

MIT License

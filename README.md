# PMP Learning - 每日备考教练 Skill

PMP（项目管理专业人士）认证备考的每日学习助手。知识库已按《PMBOK® 指南（第八版）》（©2025 PMI）更新。这是一份通用的 AI Agent 指令文档，在 Qoder、WorkBuddy、Cursor、Claude Code、ChatGPT、Claude、Coze、Dify、飞书 Aily 等平台上都能用。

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
2. **说一句话**：对 AI 说 `我是 AI 新手，帮我开始 PMP 备考，考试日期是 2026-09-05`。没有学习计划、没有进度文件、没有配置飞书推送都可以。
3. **每天继续**：说 `今日 PMP` 获取当天内容；学完后回复 `学完了`、`今天没学` 或 `做错了 N 题`。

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
3. 在对话中输入 `/pmp-learning` 调用技能，或直接说"我是 AI 新手，帮我开始 PMP 备考，考试日期是 2026-09-05"。
4. AI 会在工作区自动创建 `pmp_progress.json` 和 `PMP_Study_Plan.md`，并在对话里输出 Day 1 内容。之后每天说"今日 PMP"即可。

如果对话没有触发技能，重启会话或重新打开工作区后再试，或直接输入 `/pmp-learning`。默认在对话面板收到内容；Qoder 如提供定时任务功能，可以把 `SKILL.md` 里的通用 Prompt 配成每日定时任务，消息仍发到对话面板，或按需配置飞书推送。

## 其他平台怎么用

### WorkBuddy、Cursor、Claude Code 等本地 Agent

1. 把整个 `pmp_learning` 文件夹放进工作区（文件夹名任意，例如 `pmp-learning/`）。
2. 打开学习目录。
3. 在对话里说：`请先阅读 pmp-learning/SKILL.md，然后带我备考 PMP，考试日期是 2026-09-05`。
4. 平台支持常驻指令或项目规则时，把 `SKILL.md` 设为常驻指令，之后直接说"今日 PMP"。

### ChatGPT、Claude、Kimi 等对话式 AI

1. 新建项目或对话，上传 `SKILL.md`、`references/pmp-knowledge-map.md`、`references/progress-schema.md`、`templates/study-plan-template.md`、`templates/progress-init-template.json`。
2. 说"我是 AI 新手，帮我开始 PMP 备考，考试日期是 2026-09-05"。
3. 平台不能写本地文件时，每期结束前对 AI 说"把更新后的 pmp_progress.json 完整输出给我"，复制保存，下次对话贴回或上传。

### Coze、Dify、飞书 Aily、QoderWork 等自动化平台

1. 新建 Bot 或 Workflow，把 `SKILL.md` 写入系统提示词或知识库，`references/`、`templates/` 作为知识文件。
2. 配置定时触发器（如每天 07:00），输出节点选平台消息或 HTTP 请求节点（飞书 Webhook）。

## 功能特点

- **平台通用**：Qoder、WorkBuddy、ChatGPT、Claude、Cursor、Coze、Dify 等都能用；默认对话内输出，不绑定任何平台
- **零配置起步**：缺少计划文件、进度文件或推送配置时自动补齐
- **第八版知识覆盖**：3个思维维度 + 6项原则 + 7个绩效域 + 5个关注领域 + 40个非规定性过程 + 裁剪 + 价值交付系统 + 附录（PMO、人工智能、采购）
- **考试内容齐全**：敏捷（Scrum/Kanban/Lean/XP/SAFe）、混合方法、ECO 三大领域、PMI 道德规范、必背公式、Mindset 10条
- **智能节奏**：根据完成情况自动调整（补课、超前、考前模式）
- **进度追踪**：自动维护进度文件，记录每日完成情况和做题统计

## 文件结构

```
pmp_learning/
├── SKILL.md                          # Skill 核心指令（AI 读取此文件）
├── README.md                         # 本文件（人类阅读）
├── references/
│   ├── progress-schema.md            # 进度文件 JSON Schema
│   ├── pmp-knowledge-map.md          # PMP 知识体系全景图（第八版）
│   └── platform-setup.md             # 各平台安装、消息接收与飞书推送配置
└── templates/
    ├── progress-init-template.json   # 进度文件初始化模板
    └── study-plan-template.md        # 学习计划模板（第八版默认路线）
```

## 手动准备文件（可以跳过）

有现成的学习计划最好：准备一份 HTML / Markdown / JSON 格式的 PMP 学习计划，放进学习目录。
没有也没关系，AI 会用 `templates/study-plan-template.md` 生成 `PMP_Study_Plan.md`，进度文件也会自动创建。

如需手动初始化进度文件，复制 `templates/progress-init-template.json` 为 `pmp_progress.json`，至少填入：

- `start_date` — 备考开始日期
- `exam_date` — 考试日期（暂时没有可以留空）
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

**考试日期改了或者已经考完了怎么说？**
直接告诉 AI："考试改到 2026-10-20" 或 "我已经考完了"，AI 会更新 `exam_date` 并调整后续安排。

**我的信息会被发送到外部吗？**
学习内容和进度文件保存在本地学习目录；只有你主动配置的推送通道（如飞书机器人）会收到消息。不要把 Token、API Key 写进文件，使用环境变量配置。

## 通用 Prompt 模板

平台不支持加载 Skill 文件时，可用以下 Prompt 启动。

新手一句话版（不需要提前准备任何文件）：

```
你是我的 PMP 备考教练，基于 PMBOK 第8版教材带我每天学习。请先检查当前目录有没有 pmp_progress.json 和学习计划文件，没有就按 skill 里的模板自动创建；然后先问我考试日期，再输出 Day 1 的学习内容（知识要点、案例、10-15道练习题和解析），并在结尾给出"学完了 / 今天没学 / 做错了N题"三个回复选项。
```

标准版（按文件名和目录可直接替换）：

```
你是一个PMP备考教练，正在使用 pmp-learning skill。工作目录是 <学习目录>。
请先阅读以下文件：
- 进度文件：pmp_progress.json
- 学习计划：PMP_Study_Plan.md

然后执行每日学习任务推送：
1. 根据进度确定今天的学习主题
2. 生成知识要点详解、实际项目案例、10-15道练习题
3. 默认直接在对话中输出；仅当我已配置推送通道时才用对应通道发送
4. 更新进度文件
```

## 前置依赖

- **任意 AI 助手** — 具备对话能力；有文件读写能力可以自动维护进度，纯对话平台也能用
- **学习计划文件 + 进度文件** — 可选，缺失时自动生成
- **消息推送工具**（可选） — lark-cli / 飞书 Webhook / 钉钉 / 企微；不需要则直接在对话中输出

## 学习路线参考

| 阶段 | 时间 | 重点 |
|------|------|------|
| Phase 1 知识输入 | Week 1-4 | 6原则（含3思维维度）→ 7绩效域与40过程 → 裁剪与附录 → 敏捷 → 混合 → 伦理 |
| Phase 2 整合强化 | Week 5-6 | ECO 逐条精读 + Mindset + 开始做题 |
| Phase 3 刷题冲刺 | Week 7-9 | 全真模拟 180题 × 2次 + 错题分析 |
| Phase 4 考前调整 | Final Week | 公式速记 + Mindset + 轻量保持 |

阶段划分与周次沿用原学习方案，Phase 1 的知识点名称按第八版教材口径标注。逐日主题见 `templates/study-plan-template.md`。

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

# PMP Learning - 每日备考教练 Skill

PMP（项目管理专业人士）认证备考的每日学习推送工具。这是一份通用的 AI Agent 指令文档，兼容任意 AI 助手平台 —— 包括 QoderWork、飞书 Aily、Coze、Dify、ChatGPT、Claude、Cursor 等。

## 功能特点

- **平台无关**：纯指令文档，任何有文件读写能力的 AI 助手都能执行
- **多渠道推送**：飞书 lark-cli / 飞书 Webhook / 钉钉 / 直接对话输出 / 本地文件
- **智能节奏**：根据完成情况自动调整（补课/超前/考前模式）
- **完整知识覆盖**：PMBOK 12原则 + 8绩效域 + 10知识领域 + 敏捷 + ECO + 道德
- **进度追踪**：自动维护进度文件，记录每日完成情况和做题统计
- **Mindset 强化**：内置 PMI 解题思维 10 条规则

## 文件结构

```
pmp_learning/
├── SKILL.md                          # Skill 核心指令（AI 读取此文件）
├── README.md                         # 本文件（人类阅读）
├── references/
│   ├── progress-schema.md            # 进度文件 JSON Schema
│   └── pmp-knowledge-map.md          # PMP 知识体系全景图
└── templates/
    └── progress-init-template.json   # 进度文件初始化模板
```

## 快速开始

### 1. 准备学习计划

准备一份 PMP 学习计划文件（HTML/Markdown/JSON），包含每日学习主题和时间安排。

### 2. 初始化进度文件

复制 `templates/progress-init-template.json` 为 `pmp_progress.json`，填入：

- `start_date` — 备考开始日期
- `exam_date` — 考试日期
- `next_topics` — 第一天的学习主题

### 3. 选择你的 AI 平台

将 `SKILL.md` 的内容作为 System Prompt 或指令文档，喂给你使用的 AI 助手。

#### QoderWork

```bash
# 方法1：打包为 .skill 文件通过 UI 安装
# 方法2：复制到 skills 目录
cp -r pmp_learning/ ~/.qoderwork/skills/pmp-learning/
```

支持配置 Cron 定时任务，每天自动触发推送。

#### 飞书 Aily

1. 在 Aily 中创建一个 Bot
2. 将 SKILL.md 内容添加到 Bot 的知识库或 System Prompt
3. 配置飞书消息卡片作为输出格式
4. 设置定时触发器（如每天 07:00）

#### Coze / Dify

1. 创建一个 Bot 或 Workflow
2. 将 SKILL.md 作为 Bot 的 Prompt
3. 添加 HTTP 请求节点（飞书 Webhook 推送）
4. 配置定时触发

#### ChatGPT (GPTs) / Claude

1. 创建自定义 GPT 或使用 Claude Projects
2. 将 SKILL.md 上传为 Knowledge 文件
3. 手动触发：「请执行今天的 PMP 学习推送」
4. 内容直接在对话中输出

#### Cursor / 其他 IDE Agent

1. 将 pmp_learning/ 目录放入项目
2. 在 Agent 对话中引用 SKILL.md 作为上下文
3. Agent 通过终端脚本执行推送

### 4. 手动触发

在任何 AI 平台中直接说：

- "推送今天的 PMP 学习内容"
- "PMP Day 15"
- "今天的备考任务"
- "请按照 SKILL.md 执行今日推送"

## 通用 Prompt 模板

如果你使用的平台不支持直接加载 Skill 文件，可以用以下 Prompt 启动：

```
你是一个PMP备考教练。请先阅读以下文件：
- 进度文件：pmp_progress.json
- 学习计划：PMP_Study_Plan.html

然后执行每日学习任务推送：
1. 根据进度确定今天的学习主题
2. 生成知识要点详解、实际项目案例、10-15道练习题
3. 通过可用的方式输出给我
4. 更新进度文件
```

## 前置依赖

- **任意 AI 助手** — 具备文件读取和内容生成能力
- **学习计划文件 + 进度文件** — 见上方快速开始
- **消息推送工具**（可选） — lark-cli / 飞书 Webhook / 其他 IM API，用于 IM 消息推送；不需要则直接在对话中输出

## 学习路线参考

| 阶段 | 时间 | 重点 |
|------|------|------|
| Phase 1 知识输入 | Week 1-4 | 12原则 → 8绩效域 → 10知识领域 → 敏捷 → 混合 → 伦理 |
| Phase 2 整合强化 | Week 5-6 | ECO 逐条精读 + Mindset + 开始做题 |
| Phase 3 刷题冲刺 | Week 7-9 | 全真模拟 180题 × 2次 + 错题分析 |
| Phase 4 考前调整 | Final Week | 公式速记 + Mindset + 轻量保持 |

## 许可

MIT License

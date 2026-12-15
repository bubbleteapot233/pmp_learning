---
name: pmp-learning
description: PMP 备考每日学习教练（基于 PMBOK 第8版，按 PMI 2026 版考试内容大纲 ECO 更新）。读取学习计划和进度文件，生成个性化每日内容（知识要点、案例、练习题）并更新进度，支持自适应节奏与零配置新手起步：缺少计划文件、进度文件或推送配置时自动补齐，默认直接在对话中输出。备考时间以用户主动提出的考试日期为准，过程中可随时修改并重排计划。适用于 PMP（项目管理专业人士）认证备考全流程。兼容任意 AI Agent 平台。
version: 2.2.0
---

# PMP 备考每日学习教练

> 本 Skill 是一份结构化的 AI Agent 指令文档，适用于任何具备对话能力（最好还能读写文件）的 AI 助手，包括 Qoder、WorkBuddy、Cursor、Claude Code、ChatGPT、Claude、Coze、Dify、飞书 Aily 等。

## 使用方式与消息接收（先读）

**默认接收方式：AI 直接在对话中输出。** 用户在任意 AI 助手里对话，AI 的回复就是当天要学的知识点、案例和练习题，不需要飞书、Webhook 或 API Key。

| 接收方式 | 用户需要配置什么 | 适用场景 |
|---------|-----------------|---------|
| **对话内输出（默认）** | 无 | 所有 AI 助手，新手首选 |
| 保存为本地文件 | 无（AI 有文件写入权限即可） | 留档、打印、离线复习 |
| 飞书私聊（lark-cli） | 安装并登录 lark-cli，设置环境变量 `FEISHU_USER_ID` | 每天定时在飞书收到消息 |
| 飞书群机器人（Webhook） | 创建群机器人，设置环境变量 `FEISHU_WEBHOOK_URL` | 团队共同备考 |
| 钉钉 / 企微机器人 | 对应平台的 Webhook URL | 已在用对应 IM |

只有用户明确要求"每天定时发到飞书/钉钉/企微"时，才引导配置 IM 推送；其他情况一律用默认的对话内输出。各平台安装方式与配置步骤见 `references/platform-setup.md`。

**目录约定**：

- **Skill 目录**：`SKILL.md` 所在目录，含 `references/` 和 `templates/`。只读取，不往里写用户数据。
- **学习目录**：用户的工作区或对话目录（用户指定了目录就用指定的），存放 `pmp_progress.json`、`PMP_Study_Plan.md` 和每日内容文件。
- 本文件中的 `references/...`、`templates/...` 相对 **Skill 目录** 解析；`pmp_progress.json`、`PMP_Study_Plan.md`、`Day{NN}_*.md` 相对 **学习目录** 解析。

## 适用场景

- **新手起步**：用户说"开始 PMP 备考"、"我是 AI 新手，帮我备考 PMP"、"帮我制定 PMP 学习计划"等。
- **定时推送（进阶）**：通过 AI 平台的定时任务/调度功能，每天固定时间触发，自动推送当日学习内容。
- **手动触发**：用户说"推送今天的学习内容"、"今天的 PMP 任务"、"今日 PMP"、"PMP Day N"、"今日备考"等。
- **完成反馈**：用户说"今天学完了"、"Day X 完成"、"做错了 3 题"、"今天没学"等。

## 首次使用（新手引导）

用户第一次使用（例如说"开始 PMP 备考""我是 AI 新手"），或目标目录中没有进度文件时，按以下步骤完成初始化。不要要求用户先准备文件、先学工具或先配置推送。

1. **确认学习目录**：默认用当前工作区或对话目录；用户指定了目录就用指定的；目录不存在时创建。
2. **初始化进度文件**：学习目录中没有 `pmp_progress.json` 时，复制 Skill 目录下的 `templates/progress-init-template.json`，填入 `start_date`（今天）、`exam_date`（用户主动给出则填，未给出留空字符串）、`current_day: 1`、`current_week: 1`、`next_topics: ["考试认知与第八版全景"]`。
3. **初始化学习计划**：学习目录中没有学习计划文件时，复制 Skill 目录下的 `templates/study-plan-template.md` 为 `PMP_Study_Plan.md`，填入开始日期；用户已给出考试日期时一并填入，未给出时在考试日期处标注"待用户提供（常规模式）"，不要自行假设日期。用户已有计划文件时直接使用，不覆盖。
4. **只问一个问题**：询问考试日期（用户已说明则跳过）。用户暂未提供就按常规模式开始，不追问；之后用户随时给出或修改考试日期，按"备考时间以用户提出的考试日期为准"一节的规则更新 `exam_date`、重算倒计时并重排计划。
5. **直接开始 Day 1**：按"核心工作流"生成并输出第一天内容，默认用方式 C 在对话中输出，不要求配置 lark-cli 或 Webhook。
6. **告诉用户以后怎么用**：说"今日 PMP"获取当天内容；学完说"学完了""今天没学""做错了 N 题"反馈结果；换成别的 AI 平台继续学的最短说明见 `references/platform-setup.md`。
7. **不能写文件的纯对话平台**：例如只支持上传附件的 ChatGPT、Claude 对话窗口，跳过第 2、3 步的本地写文件，直接在对话内维护进度；每期结束时把更新后的 `pmp_progress.json` 完整输出在代码块里，提示用户复制保存，下次对话时贴回或上传。

## 前置条件

各平台的安装位置、触发方式和配置步骤见 `references/platform-setup.md`。

### 输入文件（可选，存放在学习目录，缺失时按"首次使用"自动补齐）

| 文件 | 是否必需 | 说明 |
|------|---------|------|
| 学习计划文件 | 可选 | HTML / Markdown / JSON，包含每日学习主题、知识要点和时间安排；没有时用 `templates/study-plan-template.md` 生成 `PMP_Study_Plan.md` |
| 进度文件 | 可选 | JSON，记录学习进展，详见 `references/progress-schema.md`；没有时用 `templates/progress-init-template.json` 初始化 |
| 知识库 | 内置 | `references/pmp-knowledge-map.md`，覆盖 PMBOK 第8版 6原则、7绩效域、40个过程、5个关注领域，以及敏捷、ECO、道德、公式、Mindset |

### 消息推送通道（可选）

| 通道 | 方式 | 适用平台 |
|------|------|---------|
| **直接输出**（默认） | AI 直接在对话中输出 Markdown | 任何 AI 平台，无需配置 |
| **本地文件** | 保存为 HTML/Markdown 文件 | 任何有文件写入能力的平台 |
| **飞书 IM** | `lark-cli im +messages-send` | 有 lark-cli 的平台（QoderWork、飞书 Aily 等） |
| **飞书 Webhook** | POST 到飞书机器人 Webhook URL | 任何能发 HTTP 请求的平台 |
| **飞书 API** | 调用飞书 Open API `/im/v1/messages` | 有 API 调用能力的平台 |
| **钉钉 / 企微** | 各自的 Webhook 或 API | 对应 IM 平台 |

## 核心工作流

### Step 1: 定位文件与首次初始化

确定**学习目录**：用户指定的目录优先，其次当前工作区根目录，其次当前对话目录。只在该目录查找，不要去 Skill 安装目录里找用户数据：

- 学习计划文件（匹配 `*Study_Plan*` 或 `*study_plan*`）
- 进度文件（匹配 `*progress*.json`）

```
IF 学习目录中找不到进度文件 OR start_date 为空:
    执行"首次使用（新手引导）"完成初始化
IF 学习目录中找不到学习计划文件:
    用 Skill 目录的 templates/study-plan-template.md 生成 学习目录/PMP_Study_Plan.md
```

用户提供的计划格式不固定时，读取其中的主题列表并写入进度文件的 `next_topics`，不要求用户改格式。

### Step 2: 读取进度

从进度 JSON 中提取：

```
current_day, current_week, last_study_date
completed_topics, partial_topics, next_topics
total_questions_done, correct_rate
daily_log[-1] 最后一条记录（上一次推送状态）
```

### Step 3: 读取计划 & 确定今日主题

交叉比对进度与计划：

```
IF last_day.status == "completed":
    today_topics = partial_topics(剩余) + next_topics(按当日容量)
ELIF last_day.status == "partial":
    today_topics = partial_topics(全部) + next_topics(补足)
ELIF last_day.status == "skipped":
    today_topics = partial_topics + next_topics(减量30%)
```

### Step 4: 自适应节奏

| 条件 | 策略 |
|------|------|
| 正常推进 | 按计划推送新内容 |
| 有 partial_topics | 补课 + 新内容（总量不超150%） |
| 跳学/缺学 | 温柔补课（减量30%），不施压 |
| 超前完成 | 奖励额外复习/练习题 |
| 距考试 ≤7天 | 进入 Final Review 模式：轻量复习 + 公式速记 + Mindset |
| 正确率 <60% | 增加薄弱点针对性练习 |
| 距考试已过 | 先确认用户已考完还是改期，按下方排期表的"距考试已过"行处理 |

**备考时间以用户提出的考试日期为准**：

- `exam_date` 只来自用户主动提供，Skill 不预设、不代填具体日期。用户没给考试日期时按常规模式推进，不因缺日期卡住或反复追问。
- 用户提供或修改考试日期后，以当天为起点计算距考试天数，压缩或拉伸四个阶段。历史 `daily_log` 不改，只重排未完成的主题：优先保留高权重领域和薄弱项，删减或合并低优先级主题，并把新的考试日期、倒计时和各阶段起止安排写回 `PMP_Study_Plan.md` 与 `pmp_progress.json`，同时告诉用户调整后的排期。

| 距考试天数 | 排期策略 |
|-----------|---------|
| 未提供考试日期 | 常规模式：按模板基准路线推进（Phase 1 约4周、Phase 2 约2周、Phase 3 约3周、考前7天进入 Final Review） |
| ≥70 天 | 完整走四个阶段；多出的天数用于二轮复习、错题重做和额外模拟 |
| 42-69 天 | Phase 1 压缩到约 2-3 周（只保留高频主题和薄弱项），Phase 2 约 1 周（ECO 2026 三大领域任务精读），Phase 3 约 2 周，考前 7 天进入 Final Review |
| 21-41 天 | Phase 1 约 1-2 周（按 2026 ECO 权重优先过程、人员、业务环境），Phase 2 约 3-5 天，Phase 3 约 1 周并至少完成 1 次全真模拟，考前 7 天进入 Final Review |
| 8-20 天 | 跳过系统知识输入；按 ECO 2026 三大领域和 Mindset 专项刷题，至少完成 1 次 180 题 / 240 分钟全真模拟 |
| ≤7 天 | Final Review 模式：轻量练习、公式速记、错题本和 Mindset 复盘 |
| 距考试已过 | 先确认用户是否已考完或改期：已考完则更新 `exam_date` 为实际考试日并只发送祝福；改期则更新 `exam_date` 后按新日期重排 |

### Step 5: 生成学习内容

生成前参考 `references/pmp-knowledge-map.md`，涉及第八版概念时以该文件口径为准；涉及考试参数、领域权重、任务和题型时以 `references/eco-2026.md` 为准。

**内容结构**（中文为主，穿插英文专业术语）：

1. **今日标题与学习目标**（2-3句话）
2. **知识要点详解**（每个知识点配案例或比喻帮助理解）
3. **实际项目场景案例**（将当日知识点串联到一个真实感的项目场景中）
4. **练习题**（10-15道，含选择题和情景题，覆盖预测型、敏捷/混合型和 ECO 2026 三大领域）
5. **答案与解析**（每题标注考点归属：绩效域/ECO领域 + Mindset规则）
6. **Mindset 提示**（当日相关的 PMI 解题思维）

**输出约定**（新手友好）：

- 英文术语首次出现时附中文释义，例如 Scope Creep（范围蔓延）。
- 每次输出结尾附固定反馈选项，用户可直接复制回复：

```
下一步，直接回复：
- 学完了
- 今天没学
- 做错了 N 题，薄弱点在 XX
```

**PMP 知识覆盖范围**：

- **PMBOK 第8版（2025）框架**：3个思维维度（积极主动/勇于担当/价值驱动）+ 6项原则（采用整体视角、聚焦于价值、将质量融入过程和可交付物、成为负责任的领导者、将可持续性融入所有项目领域、构建赋能型文化）；7个绩效域（治理、范围（含质量）、进度、财务、利益相关方、资源、风险）
- **40个非规定性过程**：嵌入7个绩效域，按5个关注领域（启动/规划/执行/监控/收尾）标注，含 ITTO 参考
- **裁剪**：裁剪对象（开发方法、过程、参与方式）、4个步骤、适用性筛选器、常见情况诊断
- **价值交付系统与核心术语**：项目/项目管理/输出/成果/收益/价值/项目成功、项目治理、EEF 与 OPA、组织结构、产品管理
- **生命周期与开发方法**：预测型、适应型、混合型；阶段与阶段关口；交付节奏
- **附录**：PMO（X2）、人工智能（X3：自动化/协助/增强、伦理风险）、采购（X4：合同类型、供方选择、争议解决）、演变历程（X5）
- **敏捷方法论**：Scrum（3-5-3）、Kanban（6实践+WIP）、Lean（5原则+7浪费）、XP、SAFe/LeSS/Nexus
- **混合方法**：Hybrid PM、DevOps、敏捷转型
- **ECO 2026（2026年7月生效）三大领域**：People 人员 33% / Process 过程 41% / Business Environment 业务环境 26%，共 26 项任务（人员 8、过程 10、业务环境 8）；完整任务与驱动因素见 `references/eco-2026.md`
- **PMI 道德规范**：4大支柱（Responsibility/Respect/Fairness/Honesty）
- **Mindset 10条**：PMI解题核心思维（理变析面主·仆自费不担）
- **必背公式**：EVM全系列、PERT三点估算、沟通渠道n(n-1)/2、EMV期望值、NPV/ROI

> 第8版不再单列10大知识领域，原知识领域内容并入7个绩效域；5个过程组以"关注领域"形式回归。用户使用旧版教材或题库时，讲解中可补一句新旧对应关系。

**输出格式**：Markdown（消息推送或对话输出）或 HTML（本地保存）

文件命名：`Day{NN}_{YYYY-MM-DD}.{md|html}`

### Step 6: 向用户交付内容

**"用户收到消息"的默认含义**：内容出现在 AI 的对话回复里。只要 AI 能对话，用户就能用本 Skill，不需要任何推送配置。

通道选择顺序：用户明确指定通道时按指定；用户要求定时发到飞书/钉钉/企微且已配置好对应凭证时按方式 A/B；否则默认用**方式 C 直接对话输出**。IM 推送配置步骤见 `references/platform-setup.md`。

#### 方式 C：直接对话输出（默认）

适用于任何对话式 AI 和尚未配置推送的新手——直接在对话窗口中输出 Markdown 格式的学习内容。无需额外配置。

#### 方式 D：保存为本地文件

适用于有文件写入能力的平台。保存到**学习目录**，命名为 `Day{NN}_{YYYY-MM-DD}.html` 或 `.md`，提示用户查看。

#### 方式 A：lark-cli 飞书推送

适用于安装了 `lark-cli` 的平台。由于消息内容较长（通常3000-8000字符），建议用 Python 脚本避免 shell 转义问题：

```python
import subprocess
import os

# 从环境变量或配置中获取用户ID，不要硬编码
USER_ID = os.environ.get("FEISHU_USER_ID", "<your-open-id>")
content = """...生成的Markdown内容..."""

subprocess.run([
    "lark-cli", "im", "+messages-send",
    "--user-id", USER_ID,
    "--as", "bot",
    "--markdown", content
], capture_output=True, text=True, encoding="utf-8")
```

**注意**：
- 内容较长时拆分为2-3条消息（如：主内容 + 答案解析）
- 消息间间隔3秒，避免频率限制
- 添加 `--idempotency-key` 防止重复发送

#### 方式 B：飞书 Webhook 推送

适用于任何能发送 HTTP 请求的平台（飞书 Aily、Coze、Dify 等）：

```python
import requests
import json

WEBHOOK_URL = os.environ.get("FEISHU_WEBHOOK_URL", "<your-webhook-url>")

payload = {
    "msg_type": "interactive",
    "card": {
        "header": {
            "title": {"tag": "plain_text", "content": "PMP Day NN | 日期"},
            "template": "blue"
        },
        "elements": [
            {"tag": "div", "text": {"tag": "lark_md", "content": "Markdown 内容..."}}
        ]
    }
}

requests.post(WEBHOOK_URL, json=payload)
```

### Step 7: 更新进度

推送成功后更新 `pmp_progress.json`：

```json
{
  "current_day": "N+1",
  "last_study_date": "当天日期",
  "progress": {
    "completed_topics": "追加今日已完成主题",
    "partial_topics": "清空或保留未完成项",
    "next_topics": "更新为明天计划主题",
    "total_questions_done": "累加今日题目数",
    "notes": "更新备注"
  },
  "daily_log": [{
    "date": "当天日期",
    "day": N,
    "topic": "今日主题摘要",
    "planned": ["计划项"],
    "completed": ["完成项"],
    "questions_done": 10,
    "status": "completed"
  }]
}
```

**重要**：推送后默认标记为 `"completed"`（推送即代表当日学习任务已送达）。如果用户后续反馈未完成，再更新状态。

### Step 8: 处理用户反馈

| 用户反馈 | 操作 |
|---------|------|
| "学完了"/"完成了" | 确认 `status: completed`，鼓励 |
| "做了一半" | `status: partial`，partial_topics 记录未完成项 |
| "今天没学" | `status: skipped`，明天温柔补课 |
| "做错了X题，在Y方面" | 追加到 `weak_areas`，明天增加Y相关练习 |
| "正确率Z%" | 更新 `correct_rate`，据此调整难度 |
| "考试定在 X 日" / "考试改到 X 日" | 更新 `exam_date`，按"备考时间以用户提出的考试日期为准"重算倒计时、重排未完成主题和各阶段安排，写回 `PMP_Study_Plan.md` 与 `pmp_progress.json`，并告知用户新排期 |
| "考试还没定" / "先不定考试日期" | `exam_date` 留空字符串，按常规模式推进，不追问 |
| "已考完" | 更新 `exam_date` 为实际考试日期，后续只发送祝福，不再推送新内容 |

## PMP 特有知识框架

### 四大阶段学习路线

| Phase | 时间 | 目标 | 内容重点 |
|-------|------|------|---------|
| Phase 1 知识输入 | Week 1-4 | 完成视频+教材 | 6原则（含3思维维度）→7绩效域与40过程→裁剪与附录→敏捷→混合→伦理 |
| Phase 2 整合强化 | Week 5-6 | ECO 2026 任务精读+Mindset+做题 | ECO 2026 三大领域 26 项任务（详见 references/eco-2026.md）+ Mindset 10条 |
| Phase 3 刷题冲刺 | Week 7-9 | 2次全真模拟180题 | 错题分析+弱项攻克+全真模拟（180题/240分钟） |
| Phase 4 考前调整 | Final Week | 轻量保持+充足睡眠 | 公式速记+Mindset+轻松做题 |

阶段划分和周次沿用原学习方案，是未提供考试日期时的常规节奏；Phase 1 的知识点名称按第8版教材口径标注，考试内容和权重按 2026 版 ECO 标注；用户给出或修改考试日期后按"备考时间以用户提出的考试日期为准"一节压缩或拉伸各阶段。

### 考试关键参数（2026 版 ECO）

- **适用大纲**：PMI《PMP® 考试内容大纲（ECO）— 2026 年》，2026 年 7 月起生效；旧资料中的 42%/50%/8%、230分钟、175道计分题已不适用。
- **总题数**：180题，其中170题计分、10题预备题不计分。
- **时长**：240分钟（4小时）；含2次休息各10分钟，第1次在案例研究部分之后，第2次在独立试题部分大约中间位置。
- **题型**：单项选择、多项选择为主；新增案例或场景题、基于图形的问题；CBT 机考另有增强匹配、点选题、匹配题、下拉列表题。
- **方法分布**：约40%预测型方法，60%分布在适应型/敏捷型与混合型方法。
- **ECO权重**：People 人员 33% / Process 过程 41% / Business Environment 业务环境 26%；共26项任务（人员8、过程10、业务环境8）。
- **通过线**：PMI 不公布及格分数，第三方普遍估计约65%，不是官方口径。
- **报考资格**：满足学历与项目经验四条路径之一，另需35小时与 ECO 主题一致的项目管理商业培训。
- **练习配比**：按 2026 ECO 权重分配练习题：过程约41%、人员约33%、业务环境约26%；三个领域内的题目混合预测型与敏捷/混合型情境。

### Mindset 速记口诀

**理变析面主·仆自费不担**

1. **理** — PMI理想主义（选最佳实践，非现实常见）
2. **变** — 变更走流程（评估→请求→CCB→审批→执行）
3. **析** — 先分析后行动（先看计划/数据/文件）
4. **面** — 面对面优先（面对面>视频>电话>邮件）
5. **主** — 主动不被动（主动识别风险、沟通、解决）
6. **仆** — Servant Leadership（移除障碍/赋能/保护）
7. **自** — 团队自组织（团队决定How，PM提供支持）
8. **费** — 质量是规划出来的（预防>检查>返工）
9. **不** — 不镀金（不做超出范围的工作）
10. **担** — PM担责（先分析先尝试再上报）

## 定时推送集成

不需要每天手动触发时，再按本节配置定时推送。不想配置任何工具的用户，每天对 AI 说一句"今日 PMP"即可，学习内容会直接出现在对话里。

### 通用 Prompt（适配任何 AI 平台）

无论使用哪个 AI 平台，核心 Prompt 相同（把 `<学习目录>` 换成你的实际目录）：

```
你是一个PMP备考教练，正在使用 pmp-learning skill。工作目录是 <学习目录>。
请执行每日学习任务推送：
1. 读取学习目录中的 pmp_progress.json，获取当前学习进度、考试日期 exam_date 和薄弱项
2. 读取学习目录中的 PMP_Study_Plan.md，结合进度和距考试天数确定今天的学习主题
3. 生成学习内容：知识要点详解、实际项目案例、10-15道练习题（含答案和解析），结尾附 3 个反馈选项
4. 默认直接在对话中输出；仅当我已配置飞书/钉钉/企微推送通道时，改用对应通道发送
5. 更新学习目录中的 pmp_progress.json
6. 如我提到新的考试日期，更新 exam_date 并按 skill 的排期规则重排未完成主题和学习计划
```

### 各平台安装与定时参考

| 平台 | 安装/加载方式 | 默认接收方式 | 定时推送 |
|------|--------------|-------------|---------|
| **Qoder** | 复制 Skill 目录到 `~/.qoder/skills/pmp-learning/` 或项目 `.qoder/skills/pmp-learning/` | 对话内输出 | 客户端提供定时任务时填入通用 Prompt；否则手动说"今日 PMP" |
| **通用本地 Agent**（WorkBuddy、Cursor、Claude Code 等） | 把整个 Skill 目录放进工作区，对话中引用 SKILL.md | 对话内输出 | 客户端支持定时指令时配置；否则手动 |
| **对话式 AI**（ChatGPT、Claude、Kimi、豆包等） | 上传 SKILL.md、references、templates 作为项目或对话文件 | 对话内输出 | 无，每次说"今日 PMP" |
| **自动化平台**（Coze、Dify、飞书 Aily、QoderWork） | 写入 SKILL.md，引用文件放知识库；配置定时触发器 | 平台消息或飞书卡片 | 平台定时触发器（如每天 07:00） |
| **飞书推送（可选）** | 安装 lark-cli 或创建群机器人，设置环境变量 | 飞书消息 | 用客户端定时任务调用方式 A 或 B |

详细安装与配置步骤见 `references/platform-setup.md`。

## 硬规则

1. **绝不编造考试题目** — 所有练习题必须基于已学习的知识点，不得凭空杜撰
2. **必须先读进度文件和计划** — 再生成任何内容之前
3. **日推送量不超150%** — 补课也不超量，避免学习倦怠
4. **中文输出为主** — 专业术语保留英文原文（如 Scope Creep, Gold Plating, EVM 等）
5. **UTF-8 编码** — 所有文件和消息强制使用 UTF-8
6. **考试日检查** — 如果当前日期已超过考试日期，发送祝福而非新内容
7. **飞书消息防重** — 使用 `--idempotency-key` 或消息间加延时
8. **敏感信息隔离** — 不在 Skill 文件中硬编码任何用户 ID、Token、API Key 或个人路径
9. **零门槛启动** — 缺少学习计划、进度文件或推送通道时，按"首次使用（新手引导）"自动补齐并开始，不得要求用户先配置好工具
10. **每期结尾附反馈选项** — 固定列出"学完了 / 今天没学 / 做错了 N 题"，用户可直接复制回复
11. **考试日期以用户为准** — 不预设、不编造考试日期；用户未提供时按常规模式推进，用户给出或修改后必须重算倒计时并重排计划
12. **考试口径以 2026 ECO 为准** — 讲解考试参数、领域权重和任务时使用 `references/eco-2026.md` 的口径，不混用 2020 版 ECO 的 42%/50%/8%、230分钟等旧数据

## 文件清单

| 文件 | 说明 |
|------|------|
| `SKILL.md` | 本文件 — 技能定义和工作流 |
| `references/progress-schema.md` | 进度文件 JSON Schema |
| `references/pmp-knowledge-map.md` | PMP 知识体系全景图（PMBOK 第8版 + ECO 2026 概要） |
| `references/eco-2026.md` | PMP 考试内容大纲（ECO）2026 版详解：考试参数、三大领域 26 项任务与驱动因素、与 2020 版的变化 |
| `references/platform-setup.md` | 各平台安装方式、消息接收方式与飞书推送配置 |
| `templates/progress-init-template.json` | 进度文件初始化模板 |
| `templates/study-plan-template.md` | 学习计划模板（没有现成计划时自动使用） |

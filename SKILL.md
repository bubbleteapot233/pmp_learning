---
name: pmp-learning
description: PMP 备考每日学习教练。读取进度文件和学习计划，生成个性化每日内容（知识要点、案例、练习题），通过飞书推送，并更新进度。支持自适应节奏：完成则推新内容，未完成则补课。适用于 PMP（项目管理专业人士）认证备考全流程。
version: 1.0.0
---

# PMP 备考每日学习教练

## 适用场景

- **定时推送（推荐）**：通过 QoderWork 定时任务（Cron），每天固定时间触发，自动推送当日学习内容到飞书。
- **手动触发**：用户说"推送今天的学习内容"、"今天的 PMP 任务"、"PMP Day N"、"今日备考"等。
- **完成反馈**：用户说"今天学完了"、"Day X 完成"、"做错了 3 题"、"今天没学"等。

## 前置条件

### 必需文件

1. **学习计划文件** — HTML / Markdown / JSON 格式，包含每日学习主题、知识要点和时间安排。
   - 典型文件：`PMP_Study_Plan.html`
   - 内容应覆盖：PMBOK 第7版 12原则、8绩效域、10知识领域、敏捷（Scrum/Kanban/Lean）、混合方法、PMI道德规范、ECO三大领域

2. **进度文件** — JSON 格式，记录学习进展。详见 `references/progress-schema.md`。
   - 典型文件：`pmp_progress.json`

### 推送通道（可选）

- **飞书 IM**（推荐）：通过 `lark-cli im +messages-send` 发送 Markdown 消息
- **备选**：保存为本地文件（HTML/Markdown），通过 QoderWork 呈现给用户

## 核心工作流

### Step 1: 定位文件

在用户工作区（workspace 或 Cron `contextDirs`）中查找：
- 学习计划文件（`*Study_Plan*` 或 `*study_plan*`）
- 进度文件（`*progress*.json`）

如果找不到进度文件，使用 `templates/progress-init-template.json` 初始化。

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
| 距考试已过 | 发送考试祝福，不再推送新内容 |

### Step 5: 生成学习内容

**内容结构**（中文为主，穿插英文专业术语）：

1. **今日标题与学习目标**（2-3句话）
2. **知识要点详解**（每个知识点配案例或比喻帮助理解）
3. **实际项目场景案例**（将当日知识点串联到一个真实感的项目场景中）
4. **练习题**（10-15道，含选择题和情景题，覆盖预测型和敏捷）
5. **答案与解析**（每题标注考点归属：ECO领域 + Mindset规则）
6. **Mindset 提示**（当日相关的 PMI 解题思维）

**PMP 知识覆盖范围**：

- **PMBOK 第7版**：12原则（Principles）、8绩效域（Performance Domains）
- **10大知识领域**：整合/范围/进度/成本/质量/资源/沟通/风险/采购/干系人
- **5大过程组**：启动/规划/执行/监控/收尾
- **ITTO 逻辑**：Inputs → Tools & Techniques → Outputs
- **敏捷方法论**：Scrum（3-5-3）、Kanban（6实践+WIP）、Lean（5原则+7浪费）、XP、SAFe/LeSS/Nexus
- **混合方法**：Hybrid PM、DevOps、敏捷转型
- **ECO 三大领域**：People 42% / Process 50% / Business 8%
- **PMI 道德规范**：4大支柱（Responsibility/Respect/Fairness/Honesty）
- **Mindset 10条**：PMI解题核心思维（理变析面主·仆自费不担）
- **必背公式**：EVM全系列、PERT三点估算、沟通渠道n(n-1)/2、EMV期望值、NPV/ROI

**输出格式**：Markdown（飞书推送）或 HTML（本地保存）

文件命名：`Day{NN}_{YYYY-MM-DD}.{md|html}`

### Step 6: 推送给用户

**首选：飞书推送**

由于消息内容较长（通常3000-8000字符），使用 Python 脚本避免 shell 转义问题：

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

**注意事项**：
- 内容较长时拆分为2-3条消息（如：主内容 + 答案解析）
- 消息间间隔3秒，避免频率限制
- 添加 `--idempotency-key` 防止重复发送

**备选：本地文件**

保存为 `Day{NN}_{YYYY-MM-DD}.html`，使用 `present_files` 呈现给用户。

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

**重要**：推送后默认标记为 `"completed"`（因为推送即代表当日学习任务已送达）。如果用户后续反馈未完成，再更新状态。

### Step 8: 处理用户反馈

| 用户反馈 | 操作 |
|---------|------|
| "学完了"/"完成了" | 确认 `status: completed`，鼓励 |
| "做了一半" | `status: partial`，partial_topics 记录未完成项 |
| "今天没学" | `status: skipped`，明天温柔补课 |
| "做错了X题，在Y方面" | 追加到 `weak_areas`，明天增加Y相关练习 |
| "正确率Z%" | 更新 `correct_rate`，据此调整难度 |

## PMP 特有知识框架

### 四大阶段学习路线

| Phase | 时间 | 目标 | 内容重点 |
|-------|------|------|---------|
| Phase 1 知识输入 | Week 1-4 | 完成视频+教材 | 12原则→8绩效域→10知识领域→敏捷→混合→伦理 |
| Phase 2 整合强化 | Week 5-6 | ECO逐条+Mindset+做题 | ECO People/Process/Business + Mindset 10条 |
| Phase 3 刷题冲刺 | Week 7-9 | 2次全真模拟180题 | 错题分析+弱项攻克+全真模拟 |
| Phase 4 考前调整 | Final Week | 轻量保持+充足睡眠 | 公式速记+Mindset+轻松做题 |

### 考试关键参数

- **总题数**：180题（5题测试不计分，实际175题计分）
- **时长**：230分钟（可选2次休息各10分钟）
- **预估通过线**：约65%
- **题目分布**：约50%预测型 + 50%敏捷/混合
- **ECO权重**：People 42% / Process 50% / Business 8%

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

## Cron 定时推送集成

**推荐配置**：

```json
{
  "name": "PMP每日学习推送",
  "schedule": { "kind": "cron", "expr": "0 7 * * *", "tz": "Asia/Shanghai" },
  "payload": {
    "kind": "agentTurn",
    "message": "你是一个PMP备考教练。请执行每日学习任务推送：\n1. 读取进度文件 pmp_progress.json\n2. 读取学习计划 PMP_Study_Plan.html\n3. 根据进度确定今天的学习主题，生成知识要点、案例和10道练习题\n4. 通过飞书发送给用户（使用 lark-cli im +messages-send）\n5. 更新进度文件",
    "contextDirs": ["<你的学习计划所在目录>"]
  },
  "missedRunPolicy": "run_latest"
}
```

## 硬规则

1. **绝不编造考试题目** — 所有练习题必须基于已学习的知识点，不得凭空杜撰
2. **必须先读进度文件和计划** — 再生成任何内容之前
3. **日推送量不超150%** — 补课也不超量，避免学习倦怠
4. **中文输出为主** — 专业术语保留英文原文（如 Scope Creep, Gold Plating, EVM 等）
5. **UTF-8 编码** — 所有文件和消息强制使用 UTF-8
6. **考试日检查** — 如果当前日期已超过考试日期，发送祝福而非新内容
7. **飞书消息防重** — 使用 `--idempotency-key` 或消息间加延时

## 文件清单

| 文件 | 说明 |
|------|------|
| `SKILL.md` | 本文件 — 技能定义和工作流 |
| `references/progress-schema.md` | 进度文件 JSON Schema |
| `references/pmp-knowledge-map.md` | PMP 知识体系全景图 |
| `templates/progress-init-template.json` | 进度文件初始化模板 |

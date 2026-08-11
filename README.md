# PMP Learning - 每日备考教练 Skill

PMP（项目管理专业人士）认证备考的每日学习推送工具。配合 [QoderWork](https://qoder.com) 使用，自动读取学习进度、生成个性化每日内容、推送到飞书，并更新进度。

## 功能特点

- **智能推送**：每天自动生成知识要点、实际案例、练习题，推送到飞书
- **自适应节奏**：根据完成情况自动调整（补课/超前/考前模式）
- **完整知识覆盖**：PMBOK 12原则 + 8绩效域 + 10知识领域 + 敏捷 + ECO + 道德
- **进度追踪**：自动维护进度文件，记录每日完成情况和做题统计
- **Mindset 强化**：内置 PMI 解题思维 10 条规则

## 文件结构

```
pmp_learning/
├── SKILL.md                          # Skill 定义和工作流（核心文件）
├── README.md                         # 本文件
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

### 3. 安装 Skill

将本目录安装到 QoderWork 的 Skills 中：

```bash
# 方法1：通过 QoderWork UI 安装 .skill 文件
# 方法2：直接复制到 skills 目录
cp -r pmp_learning/ ~/.qoderwork/skills/pmp-learning/
```

### 4. 配置定时推送（可选）

在 QoderWork 中创建定时任务，每天早上 7 点自动推送：

```json
{
  "name": "PMP每日学习推送",
  "schedule": { "kind": "cron", "expr": "0 7 * * *", "tz": "Asia/Shanghai" },
  "payload": {
    "kind": "agentTurn",
    "message": "请执行每日PMP学习任务推送",
    "contextDirs": ["<你的学习计划所在目录>"]
  },
  "missedRunPolicy": "run_latest"
}
```

### 5. 手动触发

在 QoderWork 中直接说：

- "推送今天的 PMP 学习内容"
- "PMP Day 15"
- "今天的备考任务"

## 前置依赖

- **QoderWork** — 桌面 AI 助手
- **lark-cli**（可选）— 飞书 CLI 工具，用于 IM 消息推送
- **学习计划文件 + 进度文件** — 见上方快速开始

## 学习路线参考

| 阶段 | 时间 | 重点 |
|------|------|------|
| Phase 1 知识输入 | Week 1-4 | 12原则 → 8绩效域 → 10知识领域 → 敏捷 → 混合 → 伦理 |
| Phase 2 整合强化 | Week 5-6 | ECO 逐条精读 + Mindset + 开始做题 |
| Phase 3 刷题冲刺 | Week 7-9 | 全真模拟 180题 × 2次 + 错题分析 |
| Phase 4 考前调整 | Final Week | 公式速记 + Mindset + 轻量保持 |

## 许可

MIT License

# 进度文件 JSON Schema

## 文件命名

推荐使用 `pmp_progress.json`，存放在学习目录（与学习计划同目录）。文件不存在时，AI 复制 Skill 目录下的 `templates/progress-init-template.json` 自动创建。

## 首次初始化规则

| 字段 | 初始化方式 |
|------|-----------|
| `start_date` | 填当天日期（YYYY-MM-DD） |
| `exam_date` | 用户主动给出则填；未给出留空字符串（常规模式，不预设日期）；用户中途给出或修改时覆盖，并重排未完成主题 |
| `current_day` / `current_week` | 固定为 1 |
| `next_topics` | 默认 `["考试认知与第八版全景"]`；用户自带学习计划时取其第一天主题 |
| `progress.phase` | 固定为 1 |

## 完整 Schema

```json
{
  "start_date": "2024-01-15",
  "exam_date": "2024-03-20",
  "current_day": 1,
  "current_week": 1,
  "last_study_date": "2024-01-15",
  "progress": {
    "phase": 1,
    "completed_topics": [],
    "partial_topics": [],
    "next_topics": ["考试认知", "PM框架入门"],
    "total_questions_done": 0,
    "correct_rate": null,
    "weak_areas": [],
    "notes": ""
  },
  "daily_log": [],
  "weekly_check": {},
  "total_questions_done": 0
}
```

## 字段说明

### 顶层字段

| 字段 | 类型 | 说明 |
|------|------|------|
| `start_date` | string (ISO日期) | 备考开始日期 |
| `exam_date` | string (ISO日期) | 用户提供的考试日期；空字符串表示尚未确定，按常规模式推进 |
| `current_day` | integer | 当前学习天数（1-based，推送后 +1） |
| `current_week` | integer | 当前周数 |
| `last_study_date` | string (ISO日期) | 最近一次推送/完成日期 |
| `progress` | object | 学习进度详情（见下方） |
| `daily_log` | array | 每日学习日志 |
| `weekly_check` | object | 每周自检清单 |
| `total_questions_done` | integer | 累计做题总数（顶层冗余，方便统计） |

### progress 对象

| 字段 | 类型 | 说明 |
|------|------|------|
| `phase` | integer | 当前学习阶段（1-4） |
| `completed_topics` | array[string] | 已完成的知识主题列表（累积追加） |
| `partial_topics` | array[string] | 已开始但未完成的主题 |
| `next_topics` | array[string] | 下一个学习日的计划主题 |
| `total_questions_done` | integer | 累计做题数 |
| `correct_rate` | float \| null | 整体正确率（0.0-1.0），null 表示尚未统计 |
| `weak_areas` | array[string] | 正确率低于60%的薄弱领域 |
| `notes` | string | 自由备注（学习心得、里程碑等） |

### daily_log 条目

每日推送后追加一条：

```json
{
  "date": "2026-08-11",
  "day": 31,
  "topic": "今日主题摘要",
  "planned": ["计划学习项1", "计划学习项2"],
  "completed": ["实际完成项1", "实际完成项2"],
  "questions_done": 10,
  "status": "completed",
  "note": "可选备注"
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `date` | string | 日期 |
| `day` | integer | 第几天 |
| `topic` | string | 主题摘要 |
| `planned` | array[string] | 计划学习项 |
| `completed` | array[string] | 实际完成项 |
| `questions_done` | integer | 当日做题数 |
| `status` | string | `pushed` / `completed` / `partial` / `skipped` |
| `note` | string | 可选备注 |

**status 含义**：
- `pushed` — 已推送但用户尚未反馈
- `completed` — 用户确认完成
- `partial` — 用户反馈只完成一部分
- `skipped` — 用户跳过/未学

### weekly_check 对象

每周结束时更新：

```json
{
  "week1": {
    "target": "自检目标描述",
    "met": true
  },
  "week2_progress": {
    "target": "自检目标",
    "status": "completed",
    "note": "周总结备注"
  }
}
```

## 考试日期变更

考试日期由用户主动提出，Skill 不预设。用户给出或修改考试日期时按以下顺序更新：

1. 覆盖 `exam_date` 为新的 ISO 日期；用户说"暂不确定"时置为空字符串。
2. 按新日期重算距考试天数，并按 `SKILL.md`"备考时间以用户提出的考试日期为准"一节的排期表重排 `partial_topics` 和 `next_topics` 的顺序。
3. 在 `progress.notes` 追加一条变更记录，写明变更当天日期和新的考试日期。
4. 同步更新 `PMP_Study_Plan.md` 中的考试日期、倒计时和各阶段起止安排；历史 `daily_log` 保持原样，不改写已完成记录。

## 迁移说明

如果已有非标准格式的进度文件：

1. 读取现有字段
2. 映射到标准 Schema（保留额外字段）
3. 以标准格式写回

常见映射：
- `done` → `completed_topics`
- `todo` → `next_topics`
- `score` → `correct_rate`
- `log` → `daily_log`

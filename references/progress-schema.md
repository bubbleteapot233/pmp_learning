# 进度文件 JSON Schema

当前版本：`schema_version: 3`。旧版进度文件按文末"迁移说明"升级。

## 文件命名

推荐使用 `pmp_progress.json`，存放在学习目录（与学习计划同目录）。文件不存在时，AI 复制 Skill 目录下的 `templates/progress-init-template.json` 自动创建。

## 数据口径：四个层次分开记录

投递、学习、作答、掌握是四件事，不能互相替代。

| 层次 | 记录字段 | 更新时机 |
|------|---------|---------|
| 投递（已推送） | `progress.delivered_topics`、`daily_log.status = pushed` | AI 推送成功后立即记录，不代表用户已学 |
| 学习（已确认） | `progress.completed_topics`、`partial_topics`、`pending_confirm`、`daily_log.status` | 仅在用户明确反馈后更新 |
| 作答（已练题） | `question_stats.generated` / `answered` / `correct`、`daily_log.questions_generated` / `questions_answered` / `questions_correct` | 生成时加 `generated`；用户作答、AI 判分或用户报告成绩时加 `answered` / `correct` |
| 掌握（已学会） | `progress.mastery[topic]` | 用户自报或小测结果；默认 `unknown`，不因推送自动改变 |

## 首次初始化规则

| 字段 | 初始化方式 |
|------|-----------|
| `schema_version` | 固定填 `3` |
| `start_date` | 填当天日期（YYYY-MM-DD） |
| `exam_date` | 用户主动给出则填；未给出留空字符串（常规模式，不预设日期）；用户中途给出或修改时覆盖，并重排未完成主题 |
| `current_day` / `current_week` | 固定为 1 |
| `next_topics` | 默认 `["考试认知与第八版全景"]`；用户自带学习计划时取其第一天主题 |
| `progress.phase` | 固定为 1 |
| 其余数组、统计、掌握度 | 空数组、0、`null`、`{}` |

## 完整 Schema

```json
{
  "schema_version": 3,
  "start_date": "2026-12-15",
  "exam_date": "2027-03-13",
  "current_day": 1,
  "current_week": 1,
  "last_study_date": "2026-12-15",
  "progress": {
    "phase": 1,
    "delivered_topics": [],
    "completed_topics": [],
    "partial_topics": [],
    "pending_confirm": [],
    "next_topics": ["考试认知与第八版全景"],
    "mastery": {},
    "weak_areas": [],
    "question_stats": {
      "generated": 0,
      "answered": 0,
      "correct": 0,
      "by_source": {
        "ai_generated": {"generated": 0, "answered": 0, "correct": 0},
        "textbook_or_eco": {"generated": 0, "answered": 0, "correct": 0},
        "user_provided": {"generated": 0, "answered": 0, "correct": 0},
        "official_sample": {"generated": 0, "answered": 0, "correct": 0}
      }
    },
    "correct_rate": null,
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
| `schema_version` | integer | 当前为 `3`；缺失或小于 3 时按迁移说明升级 |
| `start_date` | string (ISO日期) | 备考开始日期 |
| `exam_date` | string (ISO日期) | 用户提供的考试日期；空字符串表示尚未确定，按常规模式推进 |
| `current_day` | integer | 下一个学习日序号（推送后 +1）；它只表示已投递天数，不代表已学完 |
| `current_week` | integer | 当前周数 |
| `last_study_date` | string (ISO日期) | 最近一次推送/完成日期 |
| `progress` | object | 学习进度详情（见下方） |
| `daily_log` | array | 每日学习日志 |
| `weekly_check` | object | 每周自检清单 |
| `total_questions_done` | integer | 累计已作答题数，等于 `progress.question_stats.answered`；不是生成题数 |

### progress 对象

| 字段 | 类型 | 说明 |
|------|------|------|
| `phase` | integer | 当前学习阶段（1-4） |
| `delivered_topics` | array[string] | 已推送给用户的主题（推送即记录，不代表已学） |
| `completed_topics` | array[string] | 仅记录用户确认学完的主题 |
| `partial_topics` | array[string] | 用户确认只学了一部分、尚未完成的主题 |
| `pending_confirm` | array[string] | 已推送但用户尚未确认的主题；下次推送先确认，最多问一次 |
| `next_topics` | array[string] | 下一个学习日的计划主题 |
| `mastery` | object | 主题到掌握状态的映射，取值见"掌握度判定"；未出现的主题视为 `unknown` |
| `weak_areas` | array[string] | 薄弱领域，仅来自用户错题、用户自报薄弱点或小测低分，不根据已推送内容推断 |
| `question_stats` | object | 题目统计：`generated`（生成数）、`answered`（作答数）、`correct`（答对数）、`by_source`（按来源分别统计同样三项） |
| `correct_rate` | float \| null | 已作答题目的正确率（0.0-1.0），等于 `correct / answered`；`answered` 为 0 时保持 `null` |
| `notes` | string | 自由备注（学习心得、里程碑、考试日期变更记录等） |

### 题目来源标记

每道生成的题目必须标注来源、ECO 领域/任务、难度（记忆/理解/应用/分析/评估）和 Mindset 考点。进度统计使用以下四个来源键：

| 来源键 | 展示标签 | 含义 |
|--------|---------|------|
| `ai_generated` | AI 自编模拟题 | AI 根据知识点和 ECO 任务编写，非官方真题；默认来源 |
| `textbook_or_eco` | 教材/ECO 原文题 | 直接引用或改写自 PMBOK 第八版、ECO 2026 原文，需能指出章节，不编造页码 |
| `user_provided` | 用户提供题 | 用户上传或粘贴的题目，保留原来源，不篡改题干和答案 |
| `official_sample` | PMI 官方样题 | 仅当用户提供可确认的 PMI 官方样题时使用 |

### daily_log 条目

每日推送后追加一条，用户反馈后修正该条：

```json
{
  "date": "2026-08-11",
  "day": 31,
  "topic": "今日主题摘要",
  "planned": ["计划学习项1", "计划学习项2"],
  "delivered": ["实际推送项1"],
  "completed": [],
  "status": "pushed",
  "confirmation": "none",
  "questions_generated": 10,
  "questions_answered": 0,
  "questions_correct": 0,
  "note": ""
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `date` | string | 日期 |
| `day` | integer | 第几天 |
| `topic` | string | 主题摘要 |
| `planned` | array[string] | 当日计划学习项 |
| `delivered` | array[string] | AI 实际推送的学习项 |
| `completed` | array[string] | 用户确认完成的项；未反馈时为空数组 |
| `status` | string | `pushed`（默认，已推送未反馈）/ `completed`（用户确认完成）/ `partial`（部分完成）/ `skipped`（用户明确今天没学或跳过）/ `unknown`（历史数据或无法确认） |
| `confirmation` | string | 状态来源：`none`（尚未确认）/ `user`（用户反馈）/ `quiz`（小测结果）/ `legacy_auto`（旧版本自动生成的记录） |
| `questions_generated` | integer | 当日 AI 生成的题目数 |
| `questions_answered` | integer | 用户实际作答的题目数 |
| `questions_correct` | integer | 实际答对的题目数 |
| `note` | string | 可选备注 |

**写入规则**：

1. 推送后 `status` 只写 `pushed`、`confirmation` 写 `none`，不得默认写 `completed`；主题写入 `delivered_topics` 与 `pending_confirm`，不写入 `completed_topics`。
2. 用户回复"学完了"后，才把 `status` 改为 `completed`、`confirmation` 改为 `user`，并把主题从 `pending_confirm` 移入 `completed_topics`。
3. `questions_generated` 在推送时按生成题量累加；`questions_answered` / `questions_correct` 只在用户提交答案、AI 判分或用户报告"做了 A 题，对/错 B 题"时更新。
4. 用户只报告"错了 N 题"而没有说明总题数时，把薄弱点写入 `weak_areas` 和 `note`，不要猜分母，不要更新 `correct_rate`。
5. `correct_rate` 只在 `answered > 0` 时计算；没有作答记录时保持 `null`。

### 掌握度判定

`progress.mastery` 的键是主题名，取值为 `mastered` / `needs_review` / `weak` / `unknown`。小测至少 3 题才用于判定掌握度。

| 状态 | 判定条件（满足其一即可） |
|------|------------------------|
| `unknown` | 默认状态；只有推送记录，没有学习反馈或小测 |
| `needs_review` | 1. 用户确认学完但未做小测；2. 小测正确率 60%-79%；3. 用户自报"学过但没底" |
| `mastered` | 1. 小测正确率不低于 80%；2. 用户明确表示能讲清楚或已掌握 |
| `weak` | 1. 小测正确率低于 60%；2. 用户自报该主题薄弱；3. 错题集中在同一主题 |

判定为 `weak` 的主题同步写入 `weak_areas`。后续小测达标后更新掌握状态，并保留历史 `daily_log` 不改写。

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

`pmp_progress.json` 缺少 `schema_version` 或版本小于 3 时，读取旧字段后按以下规则迁移，保留额外字段，并以标准格式写回：

| 旧字段 | 迁移后字段 | 规则 |
|--------|-----------|------|
| `completed_topics` | `delivered_topics`、`legacy_unverified_topics` | 旧版推送后自动记完成，无法确认用户真的学过：全部复制到 `delivered_topics`，原值保留在 `legacy_unverified_topics`，`completed_topics` 先置空，等待用户确认后再补录 |
| `partial_topics` | `partial_topics` | 原样保留；历史自动标记的部分完成同样视作待确认 |
| `next_topics` | `next_topics` | 原样保留，学习顺序不变 |
| `total_questions_done`（旧） | `question_stats.generated` | 旧值只代表生成题量，迁入 `generated`，不计入 `answered` |
| `daily_log[].status = completed` | `status: "unknown"`、`confirmation: "legacy_auto"`、`legacy_status: "completed"` | 旧版默认在推送后写 completed，无法验证，统一降级为未知；`delivered` 填原 `planned` 或 `completed` 项 |
| `daily_log[].questions_done` | `questions_generated` | 旧值视为生成题数；`questions_answered` 与 `questions_correct` 填 0，除非 note 中有明确的用户作答记录 |
| `score` / `correct_rate`（旧） | `correct_rate: null` | 旧正确率缺少可信的作答分母，先置空，后续按新规则重建 |
| `done` | `completed_topics` | 迁移到 `legacy_unverified_topics`，不直接视为已确认 |
| `todo` | `next_topics` | 原样保留 |
| `log` | `daily_log` | 按上表逐条迁移 |

迁移完成后：

1. `schema_version` 设为 3，`total_questions_done` 设为 `question_stats.answered`（初始为 0）。
2. `mastery` 对迁移进来的主题写 `unknown`，`pending_confirm` 填需要用户确认的旧主题。
3. 向用户说明"旧版把推送自动记成完成，历史完成情况已标为待确认；回复已学到的 Day 序号可补录"。

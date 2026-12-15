"""维护用校验脚本：检查 exam-config.json 内部一致性，以及文档关键数值是否与配置同步。

用法：python scripts/check_exam_config.py
仅依赖标准库；发现问题时以非零退出码结束。
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "references" / "exam-config.json"

REQUIRED_TOP_KEYS = (
    "config_version",
    "verified_date",
    "exam",
    "eco",
    "textbook",
    "domains",
    "total_tasks",
    "method_mix",
    "exam_format",
    "passing",
    "eligibility",
)

STALE_TOKENS = ("42%", "50%", "8%", "230分钟", "230 分钟", "175道", "175 道")
EXEMPT_MARKERS = ("旧", "不适用", "2020", "已废弃", "已更新为")


def load_config() -> dict:
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def check_config(cfg: dict) -> list[str]:
    errors: list[str] = []

    for key in REQUIRED_TOP_KEYS:
        if key not in cfg:
            errors.append(f"exam-config.json 缺少顶层字段: {key}")
    if errors:
        return errors

    eco = cfg["eco"]
    if str(eco.get("version")) != "2026":
        errors.append(f"eco.version 应为 2026，实际为 {eco.get('version')!r}")
    if str(eco.get("effective_date")) != "2026-07":
        errors.append(f"eco.effective_date 应为 2026-07，实际为 {eco.get('effective_date')!r}")
    if not eco.get("source_urls"):
        errors.append("eco.source_urls 不能为空")

    domains = cfg["domains"]
    if len(domains) != 3:
        errors.append(f"domains 应有 3 个领域，实际为 {len(domains)}")
    weight_sum = sum(d.get("weight_percent", 0) for d in domains)
    if weight_sum != 100:
        errors.append(f"领域权重之和应为 100，实际为 {weight_sum}")
    task_sum = sum(d.get("task_count", 0) for d in domains)
    if task_sum != cfg["total_tasks"]:
        errors.append(f"各领域 task_count 之和 {task_sum} 与 total_tasks {cfg['total_tasks']} 不一致")
    for d in domains:
        for key in ("key", "name_zh", "name_en", "weight_percent", "task_count"):
            if key not in d:
                errors.append(f"domains 条目缺少字段 {key}: {d}")

    mix = cfg["method_mix"]
    if mix.get("predictive_percent", 0) + mix.get("adaptive_agile_hybrid_percent", 0) != 100:
        errors.append("method_mix 两项百分比之和应为 100")

    fmt = cfg["exam_format"]
    if fmt.get("scored_questions", 0) + fmt.get("pretest_questions", 0) != fmt.get("total_questions"):
        errors.append("scored_questions + pretest_questions 应等于 total_questions")
    if fmt.get("total_questions") != 180:
        errors.append(f"exam_format.total_questions 应为 180，实际为 {fmt.get('total_questions')!r}")
    if fmt.get("duration_minutes") != 240:
        errors.append(f"exam_format.duration_minutes 应为 240，实际为 {fmt.get('duration_minutes')!r}")
    breaks = fmt.get("breaks", {})
    if breaks.get("count") != 2 or breaks.get("minutes_each") != 10:
        errors.append("exam_format.breaks 应为 2 次、每次 10 分钟")
    if not fmt.get("question_types"):
        errors.append("exam_format.question_types 不能为空")

    passing = cfg["passing"]
    if passing.get("official_passing_score_published") is not False:
        errors.append("passing.official_passing_score_published 应为 false（PMI 不公布及格分数）")
    if "note" not in passing or not passing["note"]:
        errors.append("passing.note 不能为空")

    elig = cfg["eligibility"]
    if elig.get("business_training_hours") != 35:
        errors.append("eligibility.business_training_hours 应为 35")
    if len(elig.get("paths", [])) != 4:
        errors.append("eligibility.paths 应有 4 条学历与经验路径")

    return errors


def check_docs(cfg: dict) -> list[str]:
    errors: list[str] = []
    domains = cfg["domains"]
    fmt = cfg["exam_format"]

    required_phrases = [
        "exam-config.json",
        f"{domains[0]['weight_percent']}%",
        f"{domains[1]['weight_percent']}%",
        f"{domains[2]['weight_percent']}%",
        str(cfg["total_tasks"]),
        str(fmt["total_questions"]),
        str(fmt["duration_minutes"]),
    ]

    sync_docs = [
        ROOT / "SKILL.md",
        ROOT / "references" / "eco-2026.md",
        ROOT / "references" / "pmp-knowledge-map.md",
    ]
    for path in sync_docs:
        if not path.exists():
            errors.append(f"缺少文档: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        for phrase in required_phrases:
            if phrase not in text:
                errors.append(f"{path.relative_to(ROOT)} 未包含关键数值或引用: {phrase}")
        if not re.search(r"26\s*项任务", text):
            errors.append(f"{path.relative_to(ROOT)} 未包含“26 项任务”表述")

    stale_docs = [
        ROOT / "SKILL.md",
        ROOT / "templates" / "study-plan-template.md",
    ]
    stale_patterns = [
        re.compile(r"(?<!\d)42%"),
        re.compile(r"(?<!\d)50%"),
        re.compile(r"(?<!\d)8%"),
        re.compile(r"230\s*分钟"),
        re.compile(r"175\s*道"),
    ]
    for path in stale_docs:
        if not path.exists():
            errors.append(f"缺少文档: {path.relative_to(ROOT)}")
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if any(marker in line for marker in EXEMPT_MARKERS):
                continue
            for pattern in stale_patterns:
                if pattern.search(line):
                    errors.append(
                        f"{path.relative_to(ROOT)}:{lineno} 出现疑似 2020 版 ECO 旧数值: {line.strip()[:60]}"
                    )
                    break
    return errors


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not CONFIG_PATH.exists():
        print(f"FAIL: 找不到 {CONFIG_PATH}")
        return 1
    try:
        cfg = load_config()
    except json.JSONDecodeError as exc:
        print(f"FAIL: exam-config.json 不是合法 JSON: {exc}")
        return 1

    errors = check_config(cfg) + check_docs(cfg)
    if errors:
        print(f"FAIL: 发现 {len(errors)} 个问题")
        for item in errors:
            print(f"- {item}")
        return 1

    print("PASS: exam-config.json 内部一致，SKILL.md / eco-2026.md / pmp-knowledge-map.md 关键数值同步")
    print(
        "摘要: ECO {ver} | 人员 {p}% / 过程 {pr}% / 业务环境 {be}% | {tasks} 项任务 | "
        "{q} 题 / {m} 分钟".format(
            ver=cfg["eco"]["version"],
            p=cfg["domains"][0]["weight_percent"],
            pr=cfg["domains"][1]["weight_percent"],
            be=cfg["domains"][2]["weight_percent"],
            tasks=cfg["total_tasks"],
            q=cfg["exam_format"]["total_questions"],
            m=cfg["exam_format"]["duration_minutes"],
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

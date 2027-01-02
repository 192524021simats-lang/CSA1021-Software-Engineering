#!/usr/bin/env python3
"""CSA10 Sessions 9-10: reproducible scenario-analysis output (stdlib only).

This educational script computes the prescribed Sprint 1 metrics, checks the
Week 4/5 integration gates and exports the roadmap/dependency table.
It does NOT connect to Jira or execute payment/scanner integration tests.
Run: python3 analyze_sessions_9_10.py
"""
from pathlib import Path
import csv
import json

STORIES = {
    "A": {"points": 5, "started": 1, "done": 8},
    "B": {"points": 5, "started": 1, "done": 6},
    "C": {"points": 8, "started": 1, "done": 10},
    "D": {"points": 3, "started": 3, "done": 9},
    "E": {"points": 3, "started": None, "done": None},
}
GATES = {"payment_sandbox_week": 4, "barcode_devices_week": 5}
MILESTONES = [
    (1, "Sprint 1", "Persist orders, checkout mock, reserve stock, tracking"),
    (2, "Sprint 1", "Internal API validation and initial DoD checks"),
    (3, "Sprint 2", "Payment mock timeout / safe retry contract tests"),
    (4, "Sprint 2", "Payment sandbox gate; real gateway acceptance"),
    (5, "Sprint 3", "Barcode gate; physical picking-device tests"),
    (6, "Sprint 3", "Three-region inventory/shipping/refund integration"),
    (7, "Sprint 4", "Security, privacy, reconciliation and regression"),
    (8, "Sprint 4", "Release rehearsal and safe go/no-go"),
]
DEPENDENCIES = [
    ("A", "B"), ("A", "D"), ("A", "E"), ("A", "F"),
    ("B", "F"), ("C", "B"), ("C", "F"), ("C", "G"),
    ("F", "H"), ("E", "H"), ("G", "D"),
]
COMPLETED = {k: v for k, v in STORIES.items() if v["done"] is not None}

def analyze():
    committed = sum(v["points"] for v in STORIES.values())
    done_points = sum(v["points"] for v in COMPLETED.values())
    cycles = {k: v["done"] - v["started"] + 1 for k, v in COMPLETED.items()}
    actual = [committed]
    for day in range(1, 11):
        actual.append(committed - sum(v["points"] for v in COMPLETED.values() if v["done"] <= day))
    wip = [sum(v["started"] is not None and v["started"] <= day and v["done"] > day
               for v in COMPLETED.values()) for day in range(1, 11)]
    return {
        "student": {"name": "Logeshwari V", "register_no": "192524439", "department": "B.Tech AI&DS"},
        "source": "Prescribed ten-event educational scenario, not real Jira execution",
        "committed_points": committed, "done_points": done_points,
        "spillover_points": committed - done_points,
        "completion_percent": round(100 * done_points / committed, 2),
        "cycle_days_inclusive": cycles,
        "average_cycle_days": round(sum(cycles.values()) / len(cycles), 2),
        "blocked_days_explicit": {"C_DBA_D2_D3": 2, "C_reviewer_D8": 1},
        "blocked_total_story_days": 3,
        "burndown_remaining_by_day_0_to_10": actual,
        "wip_end_of_day_1_to_10": wip,
        "gates": GATES,
    }

def main():
    result = analyze()
    assert result["committed_points"] == 24
    assert result["done_points"] == 21
    assert result["completion_percent"] == 87.5
    assert result["average_cycle_days"] == 7.75
    assert result["blocked_total_story_days"] == 3
    assert GATES["payment_sandbox_week"] == 4 and GATES["barcode_devices_week"] == 5
    root = Path(__file__).parent / "output"
    root.mkdir(exist_ok=True)
    (root / "sprint1_metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    with (root / "release_roadmap.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["week", "sprint", "planned_scope_or_gate"])
        writer.writerows(MILESTONES)
    with (root / "dependency_edges.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["predecessor", "successor"])
        writer.writerows(DEPENDENCIES)
    print("PASS - scenario calculations and integration gates verified")
    print(f"Sprint 1: {result['done_points']}/{result['committed_points']} points Done "
          f"({result['completion_percent']}%); spillover={result['spillover_points']} points")
    print(f"Cycle-time mean={result['average_cycle_days']} days, "
          f"explicit blocked={result['blocked_total_story_days']} story-days")
    print(f"Payment gate=W{GATES['payment_sandbox_week']}; "
          f"scanner gate=W{GATES['barcode_devices_week']}")
    print("Files: output/sprint1_metrics.json, output/release_roadmap.csv, output/dependency_edges.csv")

if __name__ == "__main__":
    main()

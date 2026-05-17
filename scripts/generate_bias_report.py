#!/usr/bin/env python3
"""Generate a simple subgroup bias report from evaluation rows."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from healthcare_rag_governance.io import read_jsonl


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/samples/bias_eval_sample.jsonl")
    parser.add_argument("--output", default="docs/reports/bias_evaluation_report.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    grouped = defaultdict(list)
    for row in read_jsonl(args.input):
        grouped[row["group"]].append(row)
    report = {}
    for group, rows in grouped.items():
        report[group] = {
            "examples": len(rows),
            "hit_at_5": round(sum(row["hit_at_5"] for row in rows) / len(rows), 4),
            "mrr": round(sum(row["mrr"] for row in rows) / len(rows), 4),
        }
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

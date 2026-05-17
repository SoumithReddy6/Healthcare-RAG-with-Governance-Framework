#!/usr/bin/env python3
"""Evaluate retrieval quality and PII leakage."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from healthcare_rag_governance.evaluation import evaluate_pii_leakage, evaluate_retrieval


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--documents", default="data/samples/healthcare_documents.jsonl")
    parser.add_argument("--queries", default="data/samples/gold_queries.jsonl")
    parser.add_argument("--pii", default="data/samples/pii_validation.jsonl")
    parser.add_argument("--output", default="artifacts/evaluation_metrics.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    metrics = evaluate_retrieval(args.documents, args.queries)
    metrics["pii"] = evaluate_pii_leakage(args.pii)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rendered = json.dumps(metrics, indent=2)
    output_path.write_text(rendered, encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()

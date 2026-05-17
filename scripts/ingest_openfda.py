#!/usr/bin/env python3
"""Download openFDA label records and normalize them to project JSONL."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import requests

from healthcare_rag_governance.ingestion import ingest_openfda_label_results
from healthcare_rag_governance.io import write_jsonl


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", default='boxed_warning:"bleeding"')
    parser.add_argument("--limit", type=int, default=25)
    parser.add_argument("--output", default="artifacts/openfda_documents.jsonl")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    response = requests.get(
        "https://api.fda.gov/drug/label.json",
        params={"search": args.search, "limit": args.limit},
        timeout=30,
    )
    response.raise_for_status()
    documents = ingest_openfda_label_results(response.json().get("results", []))
    write_jsonl(args.output, [document.model_dump(mode="json") for document in documents])
    print(f"Wrote {len(documents)} openFDA documents to {args.output}")


if __name__ == "__main__":
    main()

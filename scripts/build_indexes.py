#!/usr/bin/env python3
"""Build local vector index and pgvector export files."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from healthcare_rag_governance.ingestion import load_documents
from healthcare_rag_governance.vectorstores import LocalVectorStore, pgvector_insert_rows, pgvector_schema


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--documents", default="data/samples/healthcare_documents.jsonl")
    parser.add_argument("--index", default="artifacts/faiss_compatible_index.json")
    parser.add_argument("--pgvector-schema", default="artifacts/pgvector_schema.sql")
    parser.add_argument("--pgvector-rows", default="artifacts/pgvector_rows.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    store = LocalVectorStore()
    store.add_documents(load_documents(args.documents))
    store.save(args.index)
    schema_path = Path(args.pgvector_schema)
    rows_path = Path(args.pgvector_rows)
    schema_path.parent.mkdir(parents=True, exist_ok=True)
    schema_path.write_text(pgvector_schema(), encoding="utf-8")
    rows_path.write_text(json.dumps(pgvector_insert_rows(store.records), indent=2), encoding="utf-8")
    print(f"Indexed {len(store.records)} documents")


if __name__ == "__main__":
    main()

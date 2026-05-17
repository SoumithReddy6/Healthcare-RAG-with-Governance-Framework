#!/usr/bin/env python3
"""Run a local healthcare RAG query with governance guardrails."""

from __future__ import annotations

import json
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from healthcare_rag_governance.ingestion import load_documents
from healthcare_rag_governance.retrieval import HealthcareRAG


def main() -> None:
    rag = HealthcareRAG(load_documents("data/samples/healthcare_documents.jsonl"))
    response = rag.answer("What does the FDA label say about serious bleeding risk?", top_k=5)
    print(json.dumps(response.model_dump(mode="json"), indent=2))


if __name__ == "__main__":
    main()

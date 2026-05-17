"""Document ingestion helpers."""

from __future__ import annotations

from healthcare_rag_governance.io import read_jsonl
from healthcare_rag_governance.schemas import HealthcareDocument


def load_documents(path: str) -> list[HealthcareDocument]:
    return [HealthcareDocument.model_validate(row) for row in read_jsonl(path)]


def ingest_openfda_label_results(results: list[dict]) -> list[HealthcareDocument]:
    documents: list[HealthcareDocument] = []
    for index, item in enumerate(results):
        warnings = " ".join(item.get("warnings", []) or item.get("boxed_warning", []) or [])
        if not warnings:
            continue
        openfda = item.get("openfda", {})
        brand = (openfda.get("brand_name") or ["Unknown FDA label"])[0]
        documents.append(
            HealthcareDocument(
                doc_id=f"openfda-{index:05d}",
                source_type="fda_label",
                title=f"FDA Drug Label - {brand}",
                section="warnings",
                text=warnings,
                url="https://open.fda.gov/apis/drug/label/",
                metadata={"brand_name": brand},
            )
        )
    return documents

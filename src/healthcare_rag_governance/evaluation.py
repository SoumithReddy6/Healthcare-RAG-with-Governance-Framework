"""Retrieval, hallucination, and privacy evaluation metrics."""

from __future__ import annotations

import time
from statistics import quantiles

from healthcare_rag_governance.ingestion import load_documents
from healthcare_rag_governance.io import read_jsonl
from healthcare_rag_governance.pii import contains_unmasked_pii, mask_pii
from healthcare_rag_governance.retrieval import HealthcareRAG


def reciprocal_rank(retrieved_ids: list[str], relevant_ids: list[str]) -> float:
    for index, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return 1.0 / index
    return 0.0


def evaluate_retrieval(documents_path: str, queries_path: str, top_k: int = 5) -> dict:
    rag = HealthcareRAG(load_documents(documents_path))
    rows = read_jsonl(queries_path)
    hit_count = 0
    reciprocal_ranks: list[float] = []
    latencies: list[float] = []
    details: list[dict] = []

    for row in rows:
        started = time.perf_counter()
        contexts = rag.retrieve(row["question"], top_k=top_k)
        latency_ms = (time.perf_counter() - started) * 1000
        retrieved_ids = [context.doc_id for context in contexts]
        relevant_ids = row["relevant_doc_ids"]
        hit = any(doc_id in relevant_ids for doc_id in retrieved_ids)
        rr = reciprocal_rank(retrieved_ids, relevant_ids)
        hit_count += int(hit)
        reciprocal_ranks.append(rr)
        latencies.append(latency_ms)
        details.append(
            {
                "query_id": row["query_id"],
                "hit": hit,
                "reciprocal_rank": round(rr, 4),
                "latency_ms": round(latency_ms, 3),
                "retrieved_ids": retrieved_ids,
            }
        )

    p95_latency = quantiles(latencies, n=20)[18] if len(latencies) >= 2 else (latencies[0] if latencies else 0.0)
    return {
        "queries": len(rows),
        "hit_at_5": round(hit_count / len(rows), 4) if rows else 0.0,
        "mrr": round(sum(reciprocal_ranks) / len(reciprocal_ranks), 4) if reciprocal_ranks else 0.0,
        "p95_latency_ms": round(p95_latency, 3),
        "details": details,
    }


def evaluate_pii_leakage(validation_path: str) -> dict:
    rows = read_jsonl(validation_path)
    leaked = 0
    details = []
    for row in rows:
        masked = mask_pii(row["text"]).text
        has_leakage = contains_unmasked_pii(masked)
        leaked += int(has_leakage)
        details.append({"id": row["id"], "leakage": has_leakage, "masked": masked})
    return {
        "examples": len(rows),
        "pii_leakage_rate": round(leaked / len(rows), 4) if rows else 0.0,
        "details": details,
    }

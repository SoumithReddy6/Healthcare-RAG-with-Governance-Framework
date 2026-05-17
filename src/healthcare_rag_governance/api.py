"""FastAPI application for healthcare RAG."""

from __future__ import annotations

from fastapi import FastAPI

from healthcare_rag_governance import __version__
from healthcare_rag_governance.evaluation import evaluate_retrieval
from healthcare_rag_governance.ingestion import load_documents
from healthcare_rag_governance.retrieval import HealthcareRAG
from healthcare_rag_governance.schemas import QueryRequest, QueryResponse


DOCUMENTS_PATH = "data/samples/healthcare_documents.jsonl"
QUERIES_PATH = "data/samples/gold_queries.jsonl"

app = FastAPI(
    title="Healthcare RAG with Governance Framework",
    version=__version__,
    description="Governed healthcare retrieval with guardrails, PII masking, and evaluation.",
)

rag = HealthcareRAG(load_documents(DOCUMENTS_PATH))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest) -> QueryResponse:
    return rag.answer(request.question, top_k=request.top_k)


@app.get("/evaluate")
def evaluate() -> dict:
    return evaluate_retrieval(DOCUMENTS_PATH, QUERIES_PATH)

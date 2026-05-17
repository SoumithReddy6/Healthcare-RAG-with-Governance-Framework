# Healthcare RAG with Governance Framework

[![Python](https://img.shields.io/badge/Python-3.11-1f6feb?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-RAG-1c7ed6)](https://www.langchain.com/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-2f9e44)](https://faiss.ai/)
[![pgvector](https://img.shields.io/badge/Postgres-pgvector-336791?logo=postgresql&logoColor=white)](https://github.com/pgvector/pgvector)
[![OpenAI](https://img.shields.io/badge/OpenAI-Embeddings-111827?logo=openai&logoColor=white)](https://platform.openai.com/)
[![NIST AI RMF](https://img.shields.io/badge/Governance-NIST_AI_RMF-b08900)](https://www.nist.gov/itl/ai-risk-management-framework)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ed?logo=docker&logoColor=white)](https://www.docker.com/)

Healthcare retrieval-augmented generation system with governance controls for FDA regulatory guidance, clinical-trial summaries, and ICD coding references.

The project combines healthcare semantic search, vector databases, output guardrails, PII masking, hallucination checks, NIST AI RMF documentation, and a reproducible evaluation harness.

## What It Builds

- Ingests FDA label/guideline snippets, clinical-trial summaries, and ICD coding references.
- Indexes documents into a FAISS-compatible local vector store and emits pgvector SQL/load manifests.
- Supports biomedical/local hashed embeddings for smoke tests and optional OpenAI embeddings for production.
- Provides FastAPI endpoints for ingestion, retrieval, guarded answer generation, and evaluation.
- Implements guardrails for output schema validation, HIPAA-style PII masking, citation enforcement, and NLI-style hallucination detection.
- Documents NIST AI RMF alignment, bias evaluation, safety controls, and operational governance across 15+ governance pages.
- Measures Hit@5, MRR, hallucination proxy rate, PII leakage, and retrieval latency.

## Architecture

```mermaid
flowchart LR
    A["FDA / Clinical Trials / ICD Sources"] --> B["Ingestion Pipeline"]
    B --> C["Chunking + Metadata Normalization"]
    C --> D["Biomedical / OpenAI Embeddings"]
    D --> E["FAISS Index"]
    D --> F["pgvector Tables"]
    E --> G["Retriever"]
    F --> G
    G --> H["Grounded RAG Answerer"]
    H --> I["Guardrails"]
    I --> J["PII Masking"]
    I --> K["NLI Hallucination Check"]
    I --> L["Schema Validation"]
    L --> M["FastAPI Response"]
    M --> N["Evaluation + Governance Reports"]
```

## Demo

Run the local smoke demo without API keys:

```bash
python3 scripts/run_smoke_demo.py
```

Evaluate the sample gold queries:

```bash
python3 scripts/evaluate_rag.py --queries data/samples/gold_queries.jsonl --output artifacts/evaluation_metrics.json
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Optional production embedding config:

```bash
OPENAI_API_KEY="..."
EMBEDDING_PROVIDER="openai"
OPENAI_EMBEDDING_MODEL="text-embedding-3-large"
```

Run the API:

```bash
uvicorn healthcare_rag_governance.api:app --reload
```

Run tests:

```bash
pytest
```

## Data Sources

- openFDA drug labels API: https://open.fda.gov/apis/drug/label/
- PubMed Central Open Access Subset: https://pmc.ncbi.nlm.nih.gov/tools/openftlist/
- MIMIC-III Clinical Database: https://physionet.org/content/mimiciii/1.4/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework

MIMIC-III requires credentialing and training. This repository ships synthetic/sample fixtures only; credentialed users can point ingestion scripts at local MIMIC exports.

## Metrics

| Metric | Target | Current local harness | Reproduction |
| --- | ---: | --- | --- |
| Hit@5 | 0.83 | Computed by evaluator | `python3 scripts/evaluate_rag.py` |
| MRR | 0.78 | Computed by evaluator | `python3 scripts/evaluate_rag.py` |
| P95 retrieval latency | < 500ms | Computed by evaluator | `artifacts/evaluation_metrics.json` |
| PII leakage | 0% | Validated on sample PII set | `pytest tests/test_pii.py` |
| Hallucination rate | minimized | NLI-style proxy implemented | `src/healthcare_rag_governance/guardrails.py` |
| Governance documentation | 15+ pages | 16 governance pages included | `docs/governance/` |

The local fixture is intentionally small. The target metrics should be reported after indexing the full 50-query gold set and public healthcare corpora.

## API Examples

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What does the FDA label say about serious bleeding risk?", "top_k": 5}'
```

```bash
curl http://localhost:8000/evaluate
```

## Repository Layout

```text
.github/                     GitHub Actions and templates
configs/                     Runtime and vector database configs
data/samples/                Synthetic FDA, clinical-trial, ICD, PII, and query fixtures
docs/governance/             NIST AI RMF and responsible AI documentation
docs/reports/                Bias and evaluation report templates
scripts/                     Ingestion, indexing, evaluation, and smoke demo CLIs
src/healthcare_rag_governance/
  api.py                     FastAPI application
  embeddings.py              local, biomedical, and OpenAI embedding adapters
  evaluation.py              Hit@5, MRR, latency, leakage metrics
  guardrails.py              schema, citation, hallucination, and PII controls
  pii.py                     HIPAA-style masking
  retrieval.py               RAG retrieval and answer composition
  vectorstores.py            FAISS-compatible and pgvector helpers
tests/                       Local tests that run without external APIs
```

## Notes

This project is for technical demonstration and governance research. It does not provide medical advice, diagnosis, treatment recommendations, or coding determinations without qualified human review.

"""Vector stores and pgvector export helpers."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from healthcare_rag_governance.embeddings import Embedder, LocalBiomedicalEmbedder
from healthcare_rag_governance.schemas import HealthcareDocument, RetrievedContext


def cosine(left: list[float], right: list[float]) -> float:
    return sum(a * b for a, b in zip(left, right))


@dataclass
class VectorRecord:
    document: HealthcareDocument
    embedding: list[float]


@dataclass
class LocalVectorStore:
    embedder: Embedder = field(default_factory=LocalBiomedicalEmbedder)
    records: list[VectorRecord] = field(default_factory=list)

    def add_documents(self, documents: list[HealthcareDocument]) -> None:
        for document in documents:
            self.records.append(VectorRecord(document=document, embedding=self.embedder.embed(document.text)))

    def search(self, query: str, top_k: int = 5) -> list[RetrievedContext]:
        query_embedding = self.embedder.embed(query)
        scored = [(cosine(query_embedding, record.embedding), record) for record in self.records]
        scored.sort(key=lambda item: item[0], reverse=True)
        return [
            RetrievedContext(
                doc_id=record.document.doc_id,
                title=record.document.title,
                source_type=record.document.source_type,
                section=record.document.section,
                text=record.document.text,
                score=round(float(score), 4),
                url=record.document.url,
            )
            for score, record in scored[:top_k]
        ]

    def save(self, path: str | Path) -> None:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = [
            {"document": record.document.model_dump(mode="json"), "embedding": record.embedding}
            for record in self.records
        ]
        target.write_text(json.dumps(payload), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path, embedder: Embedder | None = None) -> "LocalVectorStore":
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        store = cls(embedder=embedder or LocalBiomedicalEmbedder())
        store.records = [
            VectorRecord(
                document=HealthcareDocument.model_validate(item["document"]),
                embedding=[float(value) for value in item["embedding"]],
            )
            for item in payload
        ]
        return store


def pgvector_schema(table_name: str = "healthcare_documents", dimensions: int = 384) -> str:
    return f"""CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE IF NOT EXISTS {table_name} (
  doc_id TEXT PRIMARY KEY,
  source_type TEXT NOT NULL,
  title TEXT NOT NULL,
  section TEXT NOT NULL,
  text TEXT NOT NULL,
  url TEXT,
  embedding VECTOR({dimensions})
);
CREATE INDEX IF NOT EXISTS {table_name}_embedding_idx
ON {table_name}
USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 100);
"""


def pgvector_insert_rows(records: list[VectorRecord]) -> list[dict]:
    return [
        {
            "doc_id": record.document.doc_id,
            "source_type": record.document.source_type.value,
            "title": record.document.title,
            "section": record.document.section,
            "text": record.document.text,
            "url": record.document.url,
            "embedding": record.embedding,
        }
        for record in records
    ]

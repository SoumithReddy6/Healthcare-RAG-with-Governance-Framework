"""Healthcare RAG retrieval and grounded answer composition."""

from __future__ import annotations

from healthcare_rag_governance.guardrails import validate_answer
from healthcare_rag_governance.schemas import HealthcareDocument, QueryResponse
from healthcare_rag_governance.vectorstores import LocalVectorStore


class HealthcareRAG:
    def __init__(self, documents: list[HealthcareDocument] | None = None, vector_store: LocalVectorStore | None = None) -> None:
        self.vector_store = vector_store or LocalVectorStore()
        if documents:
            self.vector_store.add_documents(documents)

    def retrieve(self, question: str, top_k: int = 5):
        return self.vector_store.search(question, top_k=top_k)

    def answer(self, question: str, top_k: int = 5) -> QueryResponse:
        contexts = self.retrieve(question, top_k=top_k)
        if not contexts:
            return validate_answer("No relevant governed healthcare context was found.", contexts)
        best = contexts[0]
        answer = (
            f"Based on {best.title}, {best.text} "
            "This response is grounded in retrieved source text and should be reviewed by a qualified healthcare professional."
        )
        return QueryResponse.model_validate(validate_answer(answer, contexts).model_dump())

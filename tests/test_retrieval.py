from healthcare_rag_governance.ingestion import load_documents
from healthcare_rag_governance.retrieval import HealthcareRAG


def test_retrieves_fda_bleeding_context_at_top():
    rag = HealthcareRAG(load_documents("data/samples/healthcare_documents.jsonl"))

    contexts = rag.retrieve("serious bleeding anticoagulant warning", top_k=5)

    assert contexts[0].doc_id == "fda-bleeding-001"


def test_answer_has_citations_and_guardrail_report():
    rag = HealthcareRAG(load_documents("data/samples/healthcare_documents.jsonl"))

    answer = rag.answer("What does the FDA label say about serious bleeding risk?", top_k=5)

    assert answer.citations
    assert answer.guardrail_report.citation_count >= 1
    assert answer.retrieved_context

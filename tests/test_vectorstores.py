from healthcare_rag_governance.ingestion import load_documents
from healthcare_rag_governance.vectorstores import LocalVectorStore, pgvector_schema


def test_pgvector_schema_includes_vector_extension():
    schema = pgvector_schema("test_docs", dimensions=384)

    assert "CREATE EXTENSION IF NOT EXISTS vector" in schema
    assert "VECTOR(384)" in schema


def test_local_vector_store_searches_documents():
    store = LocalVectorStore()
    store.add_documents(load_documents("data/samples/healthcare_documents.jsonl"))

    results = store.search("atrial fibrillation coding", top_k=3)

    assert any(result.doc_id == "icd-afib-001" for result in results)

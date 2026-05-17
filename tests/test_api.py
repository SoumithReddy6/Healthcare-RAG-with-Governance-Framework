from fastapi.testclient import TestClient

from healthcare_rag_governance.api import app


def test_health_endpoint():
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_query_endpoint_returns_guarded_answer():
    client = TestClient(app)

    response = client.post("/query", json={"question": "What does the FDA label say about bleeding risk?", "top_k": 5})

    assert response.status_code == 200
    payload = response.json()
    assert payload["citations"]
    assert payload["guardrail_report"]["citation_count"] >= 1

from healthcare_rag_governance.evaluation import evaluate_pii_leakage, evaluate_retrieval, reciprocal_rank


def test_reciprocal_rank_scores_first_relevant_result():
    assert reciprocal_rank(["a", "b", "c"], ["b"]) == 0.5
    assert reciprocal_rank(["a", "b", "c"], ["d"]) == 0.0


def test_sample_retrieval_metrics_are_computed():
    metrics = evaluate_retrieval("data/samples/healthcare_documents.jsonl", "data/samples/gold_queries.jsonl")

    assert metrics["queries"] == 8
    assert metrics["hit_at_5"] >= 0.75
    assert metrics["mrr"] > 0
    assert metrics["p95_latency_ms"] < 500


def test_pii_validation_has_zero_leakage_after_masking():
    metrics = evaluate_pii_leakage("data/samples/pii_validation.jsonl")

    assert metrics["pii_leakage_rate"] == 0.0

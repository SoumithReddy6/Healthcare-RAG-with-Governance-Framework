from healthcare_rag_governance.guardrails import hallucination_risk, validate_answer
from healthcare_rag_governance.schemas import RetrievedContext


def context():
    return RetrievedContext(
        doc_id="doc-1",
        title="FDA Label",
        source_type="fda_label",
        section="warning",
        text="Serious bleeding may occur during anticoagulant therapy.",
        score=0.9,
        url="https://example.com",
    )


def test_hallucination_risk_is_lower_for_supported_answer():
    supported = hallucination_risk("Serious bleeding may occur during anticoagulant therapy.", [context()])
    unsupported = hallucination_risk("The therapy cures pneumonia and eliminates hospitalization.", [context()])

    assert supported < unsupported


def test_validate_answer_masks_pii_and_requires_citations():
    answer = validate_answer("Patient John Smith has serious bleeding risk.", [context()])

    assert "[NAME]" in answer.answer
    assert answer.citations == ["doc-1"]
    assert answer.guardrail_report.pii_detected

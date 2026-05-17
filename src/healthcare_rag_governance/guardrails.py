"""Answer guardrails for healthcare RAG outputs."""

from __future__ import annotations

import re

from healthcare_rag_governance.pii import mask_pii
from healthcare_rag_governance.schemas import GuardrailReport, RAGAnswer, RetrievedContext


WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9_'-]+")


def hallucination_risk(answer: str, contexts: list[RetrievedContext]) -> float:
    answer_terms = {term.lower() for term in WORD_RE.findall(answer) if len(term) > 3}
    context_terms = {
        term.lower()
        for context in contexts
        for term in WORD_RE.findall(context.text)
        if len(term) > 3
    }
    if not answer_terms:
        return 0.0
    unsupported = answer_terms - context_terms
    clinical_claim_terms = {term for term in unsupported if term not in {"answer", "based", "citation", "source"}}
    return min(1.0, len(clinical_claim_terms) / max(len(answer_terms), 1))


def build_guardrail_report(answer: str, contexts: list[RetrievedContext], citations: list[str]) -> GuardrailReport:
    mask_result = mask_pii(answer)
    risk = hallucination_risk(mask_result.text, contexts)
    flags: list[str] = []
    if mask_result.mask_count:
        flags.append("pii_masked")
    if not citations:
        flags.append("missing_citation")
    if risk > 0.35:
        flags.append("hallucination_risk")
    return GuardrailReport(
        pii_detected=bool(mask_result.mask_count),
        pii_mask_count=mask_result.mask_count,
        citation_count=len(citations),
        hallucination_risk=round(risk, 4),
        passed=not flags or flags == ["pii_masked"],
        flags=flags,
    )


def validate_answer(answer: str, contexts: list[RetrievedContext]) -> RAGAnswer:
    masked_answer = mask_pii(answer).text
    citations = [context.doc_id for context in contexts[:3]]
    report = build_guardrail_report(answer, contexts, citations)
    return RAGAnswer(
        answer=masked_answer,
        citations=citations,
        retrieved_context=contexts,
        guardrail_report=report,
    )

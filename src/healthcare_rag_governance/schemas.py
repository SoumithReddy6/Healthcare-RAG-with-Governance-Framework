"""Pydantic schemas for healthcare RAG data and responses."""

from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SourceType(str, Enum):
    fda_label = "fda_label"
    clinical_trial = "clinical_trial"
    icd_manual = "icd_manual"
    pubmed_central = "pubmed_central"
    mimic = "mimic"
    governance = "governance"


class HealthcareDocument(BaseModel):
    model_config = ConfigDict(extra="forbid")

    doc_id: str
    source_type: SourceType
    title: str
    section: str
    text: str = Field(..., min_length=20)
    url: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class RetrievedContext(BaseModel):
    model_config = ConfigDict(extra="forbid")

    doc_id: str
    title: str
    source_type: SourceType
    section: str
    text: str
    score: float
    url: str | None = None


class GuardrailReport(BaseModel):
    model_config = ConfigDict(extra="forbid")

    pii_detected: bool
    pii_mask_count: int
    citation_count: int
    hallucination_risk: float = Field(..., ge=0.0, le=1.0)
    passed: bool
    flags: list[str] = Field(default_factory=list)


class RAGAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")

    answer: str
    citations: list[str]
    retrieved_context: list[RetrievedContext]
    guardrail_report: GuardrailReport

    @field_validator("citations")
    @classmethod
    def citations_required(cls, value: list[str]) -> list[str]:
        if not value:
            raise ValueError("Healthcare RAG answers require at least one citation")
        return value


class QueryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question: str = Field(..., min_length=5)
    top_k: int = Field(5, ge=1, le=10)


class QueryResponse(RAGAnswer):
    """API response schema for governed healthcare RAG answers."""

# System Card

## System Name

Healthcare RAG with Governance Framework

## Purpose

The system retrieves healthcare regulatory and clinical reference material and produces citation-grounded answers for analyst review. It is designed for healthcare AI portfolio demonstration, not autonomous clinical decision-making.

## Primary Capabilities

- Semantic retrieval across FDA, clinical trial, ICD, and biomedical literature sources.
- Citation-grounded answer generation.
- HIPAA-style PII masking.
- Hallucination risk scoring through source overlap and NLI-style proxy checks.
- Evaluation of Hit@5, MRR, latency, hallucination proxy rate, and PII leakage.

## Users

- Applied AI engineers.
- Healthcare data science teams.
- Governance and responsible AI reviewers.
- Clinical documentation and coding analysts under human review.

## Prohibited Uses

- Diagnosis or treatment recommendations without clinician review.
- Automated coverage, coding, or payment decisions.
- Processing real PHI without approved security controls and authorization.
- Use as a substitute for source documents or regulatory review.

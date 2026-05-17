# Risk Register

| Risk | Severity | Control |
| --- | --- | --- |
| PII leakage | High | Regex masking, validation set, no real PHI in repo |
| Hallucinated clinical claim | High | Citation requirement and hallucination risk scoring |
| Stale regulatory content | Medium | Source URL metadata and refresh schedule |
| Biased retrieval quality | Medium | Subgroup evaluation report |
| Missing citation | High | Schema validation rejects uncited answers |
| Misuse as medical advice | High | Intended-use limits and human oversight workflow |
| Vector database drift | Medium | Versioned index build manifests |
| Prompt injection in source text | Medium | Source filtering and output schema validation |

# Audit Logging Plan

Recommended audit fields:

- Request timestamp
- User or service identifier
- Query text hash
- Retrieved document IDs
- Citation IDs
- Guardrail flags
- PII mask count
- Model or retriever version
- Latency

Avoid logging raw PHI unless the deployment has approved privacy controls, encryption, access control, retention policy, and audit review.

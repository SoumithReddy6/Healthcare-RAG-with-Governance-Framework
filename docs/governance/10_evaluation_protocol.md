# Evaluation Protocol

The gold evaluation set should contain at least 50 clinical/regulatory queries.

Each query should include:

- Query identifier
- User-facing question
- Relevant document identifiers
- Source category
- Difficulty tag

Metrics:

- Hit@5
- MRR
- P95 retrieval latency
- Hallucination proxy rate
- PII leakage rate

Evaluation should be rerun after every data refresh, embedding change, retriever change, or prompt change.

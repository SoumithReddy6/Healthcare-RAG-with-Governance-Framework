# NIST AI RMF Alignment

## Govern

- Establish ownership for model behavior, data quality, privacy, and evaluation.
- Maintain a risk register and documented acceptance criteria.
- Require human approval before clinical, coding, or operational use.

## Map

- Identify users, deployment context, data sources, foreseeable misuse, and affected stakeholders.
- Classify risks related to privacy leakage, hallucinated medical claims, subgroup performance gaps, and stale regulatory content.

## Measure

- Track Hit@5, MRR, latency, hallucination proxy rate, PII leakage, invalid output rate, and subgroup retrieval quality.
- Maintain documented evaluation sets and versioned results.

## Manage

- Apply guardrails before response delivery.
- Escalate high-risk answers to human review.
- Monitor drift, failures, incidents, and content freshness.

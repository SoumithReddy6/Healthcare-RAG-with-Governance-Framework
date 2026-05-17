# Hallucination Detection Policy

The system scores hallucination risk by comparing answer terms against retrieved context terms. Production deployments can replace this proxy with an NLI model trained for biomedical entailment.

Policy:

- Answers require citations.
- Unsupported claims increase hallucination risk.
- High-risk answers are flagged for human review.
- Medical advice phrasing is prohibited.

The hallucination score is not treated as proof of factuality. It is a triage signal.

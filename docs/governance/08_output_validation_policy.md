# Output Validation Policy

All responses must conform to the `RAGAnswer` schema.

Required fields:

- `answer`
- `citations`
- `retrieved_context`
- `guardrail_report`

Validation rules:

- At least one citation is required.
- Retrieved context must include source metadata.
- PII masking is applied before response delivery.
- Guardrail flags must be exposed to the caller.

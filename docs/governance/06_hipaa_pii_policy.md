# HIPAA-Style PII Policy

The repository does not include real PHI. Synthetic examples are used to validate masking for common identifiers.

Masked categories:

- Names
- Dates
- Phone numbers
- Email addresses
- Medical record numbers
- Street addresses

Controls:

- Mask PII before answer validation.
- Run leakage tests before deployment.
- Avoid logging raw user inputs in production unless approved controls exist.
- Treat all clinical text as sensitive even when de-identified.

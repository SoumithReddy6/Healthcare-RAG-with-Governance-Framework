# Deployment Controls

Required controls:

- TLS for all network traffic
- Authentication for API access
- Least-privilege database credentials
- Encrypted storage for indexes and logs
- Source refresh schedule
- Guardrail enforcement before response delivery
- Human escalation path

AWS deployment options:

- ECS or App Runner for FastAPI
- RDS PostgreSQL with pgvector
- S3 for source artifacts and evaluation reports
- CloudWatch for logs and alerts
- IAM roles with least privilege

# Bias Evaluation Report Template

## Summary

This report documents subgroup retrieval quality for the healthcare RAG system.

## Metrics

- Hit@5 by subgroup
- MRR by subgroup
- Failure examples
- Worst-group gap

## Current Status

The repository includes a synthetic sample and `scripts/generate_bias_report.py`. Production use should replace the sample with approved evaluation data.

## Mitigation Examples

- Expand source coverage for underperforming categories.
- Add query rewrites for terminology variation.
- Review embedding model behavior by subgroup.
- Add manual review for sensitive or low-confidence answers.

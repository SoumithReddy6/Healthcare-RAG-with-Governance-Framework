# Bias Evaluation Report

## Objective

Measure whether retrieval quality differs across stakeholder or demographic subgroups when subgroup labels are available and appropriate to use.

## Metrics

- Hit@5 by subgroup
- MRR by subgroup
- Failure examples by subgroup
- Difference between best and worst subgroup scores

## Current Fixture

The sample report uses synthetic subgroup rows in `data/samples/bias_eval_sample.jsonl`.

## Required Production Additions

- Define clinically and legally appropriate subgroup labels.
- Avoid collecting sensitive attributes unless justified.
- Review subgroup findings with domain experts.
- Document mitigation decisions and residual risk.

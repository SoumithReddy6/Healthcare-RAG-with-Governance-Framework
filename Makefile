.PHONY: install test demo evaluate api

install:
	pip install -r requirements.txt

test:
	pytest

demo:
	python3 scripts/run_smoke_demo.py

evaluate:
	python3 scripts/evaluate_rag.py --queries data/samples/gold_queries.jsonl --output artifacts/evaluation_metrics.json

api:
	uvicorn healthcare_rag_governance.api:app --reload

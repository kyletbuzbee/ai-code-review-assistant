# Foundry Coding Agent

A modular coding agent for Microsoft AI Foundry: tools for repo IO, lint/tests, controlled exec, RAG, synthetic training datasets, evaluation harness, telemetry, and deployment.

## Quick start
1. Copy .env.example to .env and fill Foundry/Azure settings.
2. (Optional) Add docs/*.md and run `python src/rag/indexer.py` to build your search index.
3. Start dev: `uvicorn src.app:app --reload --port 8000`
4. Test: `ruff check . && pytest -q`

## Training
- Generate synthetic instruction-tuning data:
python src/training/synth/generate_synthetic.py

Code
- Validate datasets:
python src/training/fine_tune/prepare.py

Code
- Upload datasets to Foundry and fine-tune per `src/training/fine_tune/config.yaml`. Update `FOUNDRY_MODEL_NAME` to your fine-tuned model.

## Evaluation
- Add tasks in `src/eval/tasks/`.
- Run harness (wire into CI or pytest); compute metrics via `src/eval/metrics.py`.

## Guardrails
- Policies in `src/guards/policy.md`; validators and red-team checks guard write operations and execution.

## Deployment
- Dockerfile and Azure Container Apps bicep in `infra/`.
- Configure OTLP endpoint for tracing in `.env`.

## Notes
- Tone and outputs align to Properties 4 Creations: East Texas focus, accessibility, clarity.
- Index your site/readmes into docs/*.md for grounded responses about your mission.

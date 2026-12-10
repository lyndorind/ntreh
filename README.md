# REST Service (Lab 2)

FastAPI REST service for Git workflow practice.

## Run
```bash
uv sync
uv run uvicorn rest_service.main:app --reload
```
Swagger UI: http://127.0.0.1:8000/docs
Endpoints: /, /health, /items, /items/{item_id}
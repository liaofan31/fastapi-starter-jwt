# FastAPI JWT Starter

Production-ready minimal JWT auth starter featuring registration, token issuance, and a protected endpoint.

## Features
- JWT auth with HS256
- In-memory demo user store (replace with DB in real projects)
- `register`, `token`, and `me` endpoints
- Pytest, Ruff, Black, and GitHub Actions CI

## Quickstart
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to try endpoints.

## Tests
```bash
pytest
```

## Lint
```bash
ruff check . && black --check .
```

## Environment
Configure via env vars:
- `SECRET_KEY` (default: change-this-in-prod)
- `ALGORITHM` (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` (default: 60)

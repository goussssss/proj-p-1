# patient-monitoring-assistant

Backend service for the Philips Patient Monitoring Fleet Reliability & Maintenance Intelligence Assistant (Week 1).

## Setup

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

## Run

```
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

## Endpoints

| Method | Path | What it does |
|--------|------|--------------|
| GET | /health | Checks the app is running |
| GET | /products | Lists supported product models |
| POST | /query | Answers a question (fixed answers for now) |

## Tests and linting

```
python -m pytest -v
pylint app tests
```

## Project structure

- `app/api` – API endpoints
- `app/services` – app logic
- `app/schemas` – Pydantic request and response models
- `app/config.py`, `app/logging_config.py`, `app/errors.py` – settings, logging, error handling
- `tests` – automated tests

## Approach

<write a few lines in your own words>

## Learnings

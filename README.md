# patient-monitoring-assistant

Backend service for the Philips Patient Monitoring Fleet Reliability & Maintenance Intelligence Assistant (Week 1).

## Setup

```
python -m venv myvenv
source myvenv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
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

- `app/router` – one file per endpoint (health, products, query)
- `app/services` – app logic
- `app/schemas` – Pydantic request and response models
- `app/config` – settings from environment variables, constants and logging setup
- `app/errors.py` – centralized error handling
- `tests` – automated tests for the endpoints and error handling

## Approach

I started by setting up the basics first: a virtual environment, the required packages, and a Git repository. Then I split the code into separate parts so that each part has one job.

- `router/` has one file for each endpoint. These files only receive requests and send back responses.
- `services/assistant_service.py` has the actual logic, like listing products and checking which product a question is about.
- `schemas/models.py` has the Pydantic models that decide what a valid request and response look like.
- `config/settings.py` reads settings from environment variables, so nothing is hardcoded and no secrets go into the repository.
- `config/constants.py` keeps fixed values like the product list, length limits and error messages in one place.
- `config/logging_config.py` prints logs in JSON format so they are easy to read and search.
- `errors.py` handles all errors in one place, so every error response looks the same.

For this week, the answers from `/query` are fixed. The app checks if the question mentions a supported product code (like MX40) and replies based on that. No AI model is used yet.

After the code was working, I wrote tests for all three endpoints and for error handling, including bad inputs like an empty question, and ran Pylint to make sure the code follows PEP 8. I used feature branches and merge requests on GitLab to add each part step by step.

## Learnings

I come from an ECE background and this was my first time working with FastAPI and building a backend service, so most of this was new to me.

- **FastAPI:** I learned how to create GET and POST endpoints and that FastAPI automatically creates API documentation at `/docs`, which made testing much easier.
- **Pydantic:** I understood how models validate incoming data. For example, if the question is empty or missing, the request is rejected before it reaches my logic.
- **Project structure:** At first I thought everything could go in one file, but splitting it into layers made the code easier to read, test and change.
- **Dependency injection:** I learned how `Depends()` passes things like settings and the service into endpoints instead of creating them inside each function.
- **Settings vs constants:** I learned that values which change between environments go in environment variables, while fixed values go in a constants file.
- **Logging and error handling:** I saw how structured logs help in understanding what happened in the app, and why handling errors in one place keeps responses consistent.
- **Testing:** I learned to write tests with pytest and FastAPI's TestClient, and to test wrong inputs, not just correct ones.
- **Pylint:** My first run gave a low score because of missing `__init__.py` files and missing final newlines. Fixing these helped me understand how Python packages work.
- **Git and GitLab:** I practiced creating feature branches, pushing code, raising merge requests and getting reviews before merging.
- **Debugging:** I got a "405 Method Not Allowed" error when I opened `/query` in the browser. I learned that the browser sends a GET request, while that endpoint only accepts POST.
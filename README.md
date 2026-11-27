# First Python Application — FastAPI (TP3 CI)

## Description

A small FastAPI application from TP2, extended in TP3 with a subtraction endpoint,
unit tests, code coverage, Pylint quality checks and a GitHub Actions CI pipeline.

### Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Returns `{"message": "it works !"}` |
| GET | `/addition?a=&b=` | Addition (`developer: Dev1`) |
| GET | `/soustraction?a=&b=` | **New:** subtraction (`developer: Dev1`) |
| POST | `/multiply?a=&b=` | Multiplication (`developer: Dev2`) |
| POST | `/divide?a=&b=` | Division, with division-by-zero handling (`developer: Leader`) |
| DELETE | `/remove/{item_id}` | Deletes an item |
| PUT | `/update/{item_id}?name=` | Updates an item |

Example: `GET /soustraction?a=10&b=4` returns
`{"result a-b=": 6, "developer": "Dev1"}`.

## Installation

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install fastapi==0.143.2 uvicorn==0.42.0 httpx==0.28.1 pytest==9.2.0 pytest-cov==7.1.0 pylint==4.1.4
```

## Running the Application

```bash
uvicorn main:app --reload
```

Open http://127.0.0.1:8000 or the Swagger UI at http://127.0.0.1:8000/docs.

## Tests

`test_main.py` uses `TestClient` from FastAPI and covers every endpoint, including
division by zero and the new subtraction endpoint.

```bash
pytest -v                                            # 8 passed
pytest -v --junitxml=report.xml                      # JUnit report for CI
pytest -v --cov                                      # coverage in the terminal
pytest -v --cov=. --cov-report=html                  # browse htmlcov/index.html
pytest --cov=. --cov-report=term --cov-report=xml:coverage.xml
```

Coverage: **100%** (`main.py` 25/25 statements, `test_main.py` 35/35 statements).

## Code Quality

```bash
pylint main.py test_main.py
```

Result: **10.00/10** (module and function docstrings added).

## CI Pipeline (GitHub Actions)

Workflow: `.github/workflows/ci.yml`, triggered on push to `main` /
`feature/soustraction-with-unit-tests` and on pull requests. Jobs run in
`python:3.12` containers:

1. `pylint` — *code_quality* stage: `pylint main.py test_main.py`
2. `run-test` — *test* stage (needs `pylint`): `pytest -v --junitxml=report.xml`,
   uploads artifact `junit-report`
3. `calculate-coverage` — *test* stage (needs `pylint`):
   `pytest --cov=. --cov-report=term --cov-report=xml:coverage.xml`, uploads
   artifact `coverage-report` and writes the coverage percentage to the Actions
   job summary (GitHub's equivalent of GitLab's `coverage: regex`)

GitHub Actions has no literal "stages"; `needs: pylint` enforces that quality runs
before tests. Generated files (`.venv/`, caches, `report.xml`, `coverage.xml`,
`htmlcov/`) are ignored by Git.

## Project Structure

```text
.
├── .github/workflows/ci.yml
├── .gitignore
├── README.md
├── main.py
├── requirements.txt
└── test_main.py
```

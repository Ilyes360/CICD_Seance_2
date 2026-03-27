$ErrorActionPreference = "Stop"

.\.venv\Scripts\python -m pytest --cov=. --cov-report=term-missing --cov-report=html

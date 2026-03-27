# CICD Seance 2 - Django + Pytest + Ruff

Projet Python configure avec:
- Django comme framework principal
- `pytest` + `pytest-django`
- `pytest-cov` pour la couverture
- `ruff` pour le linting
- un fixture `Flask test_client` pour des tests Flask en parallele

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -e ".[dev]"
```

## Commandes utiles

```bash
python manage.py migrate
python manage.py runserver
pytest
ruff check .
```

## Scripts PowerShell

Depuis la racine du projet:

```powershell
.\scripts\test.ps1
.\scripts\test-cov.ps1
.\scripts\lint.ps1
```

- `test.ps1`: execute les tests
- `test-cov.ps1`: execute les tests avec couverture (`term-missing` + rapport HTML dans `htmlcov/`)
- `lint.ps1`: lance le linter Ruff

## Tests inclus

- Test Django: verifie l'endpoint `/` (healthcheck)
- Test Flask: verifie l'endpoint `/health` via `test_client`

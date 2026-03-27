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
- Tests utilitaires:
  - `capitilizer`: normalisation de casse + validation d'entree
  - `average`: moyenne arrondie a 2 decimales + gestion des cas limites
  - `slugify`: transformation d'un texte en slug URL (minuscules, espaces entre mots -> `-`, suppression des caracteres speciaux)
  - `clamp`: limitation d'une valeur numerique entre une borne min et max
- Tests validateurs:
  - `is_valid_email`: verification d'un format email minimal
  - `isValidPassword`: verification des regles de complexite et retour des erreurs cumulees
  - `isValidAge`: verification d'un age entier entre 0 et 150

## Utilitaires disponibles

Le fichier `src/utils.py` contient les fonctions:

- `capitilizer(text)`
- `average(numbers)`
- `slugify(text)`
- `clamp(value, min_value, max_value)`

## Validateurs disponibles

Le fichier `src/validator.py` contient les fonctions:

- `is_valid_email(value) -> bool`
- `isValidPassword(value) -> {"valid": bool, "errors": list[str]}`
- `isValidAge(value) -> bool`

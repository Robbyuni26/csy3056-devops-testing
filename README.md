# Ghanaian Takeaway Allergen Checker

A small Python coursework prototype that decides whether a fictional menu item may be recommended for a selected set of allergens. The menu data is synthetic and must not be used to make real food-safety decisions.

## Decision rules

- Block a dish when a selected allergen appears in either `contains` or `may_contain`. Different names for the same allergen match each other, so `peanut`, `peanuts`, `groundnut` and `groundnuts` are treated as one allergen.
- Block a dish as `unrecognised_allergen` when the customer enters a word the checker does not know, such as a typo. The accepted names are listed in `ALLERGEN_NAMES` in `src/component.py`.
- Block a dish as `information_unknown` when allergen fields are missing, the record is incomplete, it is not verified, or it lists an allergen word the checker does not know.
- Allow a dish only when both allergen lists are present and valid, `information_complete` and `verified` are exactly `true`, every allergen word is recognised, and there is no selected allergen match.
- Invalid data types raise `ValueError` rather than being silently treated as safe.

All comparisons ignore letter case and surrounding whitespace. The prototype does not store customer identities or provide medical advice.

## Requirements

- Python 3.11 or later
- Docker (optional, for the container demonstration)

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate       # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.component peanut
```

The command prints a JSON decision for each fictional sample dish. Try another allergen, such as `sesame`, to see a different result.

## Run tests

```bash
python -m pytest
python -m pytest -m integration
python -m pytest -m regression
```

The suite separates unit, integration and regression tests so the pipeline can display each result. Add a test before changing a decision rule, then retain it to prevent the same defect from returning.

## Package a release

```bash
python scripts/package_release.py
```

The script reads `VERSION` and creates a ZIP in `dist/`. Jenkins supplies a build number so each archived artifact can be identified.

## Jenkins and Docker

The Jenkinsfile runs on a Windows or Linux agent with Python 3.11+, Git and Docker available; it picks `bat` or `sh` automatically (on Windows, Docker Desktop must be running). Configure a Jenkins Pipeline job to use this GitHub repository and its Jenkinsfile. The pipeline runs source validation and all test groups before it archives a versioned ZIP or builds/runs the tagged image. Docker images use `allergen-checker:<version>-<build number>`.

Build results and the commits they ran on are recorded in [evidence/README.md](evidence/README.md).

## Safety and data limits

All menu records are invented for testing. Recipes and allergen risks vary, and the component does not know kitchen processes or cross-contamination conditions. A real food business must maintain accurate allergen information and confirm a customer's requirements through its own procedures. The program's `allowed` result is only a result for the supplied sample record; it is not a guarantee that real food is safe.

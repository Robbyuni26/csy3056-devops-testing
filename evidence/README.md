# Evidence status

## Captured locally

- `pytest-all.txt`: complete local test suite.
- `pytest-integration.txt`: integration marker run.
- `pytest-regression.txt`: regression marker run.
- `regression-failure-local.txt` and `regression-pass-local.txt`: local demonstration that omitting the `may_contain` check fails the regression test, followed by a passing run after restoring the correct code.
- `local-demo-output.json`: sample component output for the selected allergen `peanut`.

## Still required from your own GitHub/Jenkins/Docker setup

- Public GitHub repository URL, meaningful commit history, feature branch and merged pull request.
- Jenkins Stage View and console output.
- A failed Jenkins build caused by the regression defect, followed by a successful build linked to the corrective commit.
- Jenkins archived versioned ZIP and tagged Docker image.
- Docker build and running-container output. Docker is not installed in the current workspace, so no image was built here.
- Video demonstration URL (maximum 10 minutes) and accessible permissions.

Replace this checklist with the actual evidence and remove items that no longer apply before submitting.

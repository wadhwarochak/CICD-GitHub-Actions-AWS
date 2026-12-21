# GitHub Actions – Project Notes

## What is GitHub Actions?
GitHub Actions is GitHub's automation platform. It runs workflows in response to repository events such as pushes and pull requests.

## Workflow in this project
- Workflow file: `.github/workflows/cicd.yml`
- Workflow name: `ETL Pipeline CI-CD`
- Runner: `ubuntu-latest`
- Python version: `3.15`

## Workflow triggers
The workflow runs when:
- Code is pushed to the `main` branch.
- A pull request targets the `main` branch.

## Jobs
The workflow contains two jobs:

### 1. `test` – Continuous Integration
- Checks out the repository.
- Sets up Python.
- Installs dependencies from `requirements.txt`.
- Runs Pytest with coverage reporting.

Command:
```bash
python -m pytest -v --cov=src --cov-report=term-missing
```

### 2. `deploy` – Continuous Deployment
- Depends on the `test` job through `needs: test`.
- Runs only for a push to `main`.
- Checks out the code and installs dependencies.
- Executes the ETL pipeline using `python -m src.pipeline`.
- Authenticates with AWS.
- Uploads the generated files to Amazon S3.

## Important workflow concepts used
- `on`: defines workflow triggers.
- `jobs`: defines independent units of work.
- `runs-on`: selects the runner environment.
- `steps`: lists the actions and commands in a job.
- `uses`: runs a reusable action.
- `run`: executes shell commands.
- `needs`: defines a job dependency.
- `if`: controls conditional execution.
- `permissions`: grants the workflow the permissions it needs.

## Why separate CI and CD jobs?
Separating the jobs makes responsibilities clear. The deployment job waits for the test job to succeed, so a failed test run prevents deployment.

## Key project result
The workflow completed successfully. Both the test and deployment jobs passed, and the generated outputs were verified in S3.

# CI/CD Architecture – Project Notes

## Project objective
Automate testing, execution and deployment of a Python ETL pipeline using GitHub Actions and AWS.

## End-to-end flow

1. A developer pushes code to `main` or opens a pull request targeting `main`.
2. GitHub Actions starts the workflow.
3. The `test` job sets up Python and installs project dependencies.
4. Pytest runs the unit and integration tests and reports coverage.
5. For a push to `main`, the `deploy` job starts after the `test` job succeeds.
6. The deployment job executes the Python ETL pipeline.
7. GitHub Actions obtains temporary AWS credentials through OIDC and an IAM role.
8. The job uploads the generated Parquet and JSON files to Amazon S3.

## CI – Continuous Integration
The CI job validates the code through automated tests.

It:
- Checks out the repository.
- Sets up Python 3.15.
- Installs `requirements.txt`.
- Runs the test suite with coverage.

## CD – Continuous Deployment
The CD job deploys the ETL outputs.

It:
- Requires the `test` job to succeed.
- Runs only on a push to `main`.
- Executes `python -m src.pipeline`.
- Configures AWS credentials through OIDC.
- Verifies the AWS identity with STS.
- Copies the output files to S3.

## Deployment condition
```yaml
needs: test
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```

`needs: test` creates the dependency. The `if` condition restricts deployment to pushes to the `main` branch.

## Important distinction
The project uses one workflow file, `cicd.yml`, but it contains two separate jobs: `test` and `deploy`. A single workflow file does not mean CI and CD are the same job.

## Verified outputs
- `orders.parquet`
- `pipeline_summary.json`

Both objects were confirmed in the S3 bucket's `processed/` prefix.

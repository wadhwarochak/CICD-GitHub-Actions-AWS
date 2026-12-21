# Project Learnings and Verification

## Project summary
This project demonstrates a GitHub Actions CI/CD workflow that tests a Python ETL application and deploys its generated outputs to Amazon S3.

The primary focus is CI/CD automation. The Python ETL pipeline is the workload being tested and deployed.

## What was implemented
- GitHub Actions workflow with CI and CD jobs in `.github/workflows/cicd.yml`.
- Push and pull-request triggers targeting `main`.
- Python dependency installation.
- Unit and integration testing with Pytest.
- Coverage reporting.
- Deployment job dependency using `needs: test`.
- Conditional deployment for pushes to `main`.
- AWS authentication using GitHub OIDC and an IAM role.
- AWS identity verification with STS.
- Automated upload of ETL outputs to S3.

## Test results
The latest local test run recorded:
- 20 tests passed.
- 95% overall code coverage.

## ETL sample results
The sample dataset produced:
- Input records: 8
- Valid records: 8
- Rejected records: 0
- Completed orders: 6
- Total order amount: ₹93,500
- Recognized revenue: ₹88,000

## Deployment verification
The GitHub Actions workflow completed successfully:
- CI test job passed.
- CD deployment job passed.
- ETL pipeline execution passed.
- AWS credentials were configured successfully.
- AWS STS identity verification passed.
- S3 upload completed successfully.

The S3 Console showed both `orders.parquet` and `pipeline_summary.json` under the `processed/` prefix.

## Key concepts learned
- Workflow triggers, runners, jobs and steps.
- Job dependencies and conditional execution.
- Automated testing in CI.
- CI/CD separation within one workflow.
- OIDC-based AWS authentication.
- IAM trust policies and least-privilege permissions.
- AWS STS identity verification.
- Automated S3 deployment.

## Project scope boundary
The completed implementation uses GitHub Actions, Python, AWS OIDC, IAM and Amazon S3. AWS Glue, Athena, CloudFormation, scheduled workflows and multi-environment approvals are not part of this completed project scope.

## Useful commands

Run tests:
```bash
python -m pytest -v --cov=src --cov-report=term-missing
```

Run the ETL pipeline locally:
```bash
python -m src.pipeline
```

Check Git changes:
```bash
git status
```

 <p align="center">
  <img src="assets/readme-banner.png" width="100%" alt="CI/CD Pipeline with GitHub Actions and AWS">
</p>

<h1 align="center">CI/CD Pipeline with GitHub Actions and AWS</h1>

<p align="center">
  Automating Python ETL Testing, Execution and Deployment
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?logo=githubactions" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/AWS-S3%20%7C%20IAM%20%7C%20OIDC-orange?logo=amazonaws" alt="AWS">
  <img src="https://img.shields.io/badge/Pytest-20%20Tests-success?logo=pytest" alt="Pytest">
</p>

---

## Project Overview

A hands-on CI/CD implementation demonstrating how **GitHub Actions** can automate the testing, execution and deployment of a Python-based ETL pipeline to AWS.

The primary focus is on implementing CI/CD practices using GitHub Actions, with Python ETL serving as the application being automated.

The project integrates GitHub Actions with AWS using OpenID Connect (OIDC) for secure authentication and Amazon S3 for storing processed data outputs.

## Business Use Case

An e-commerce application receives customer order data containing order IDs, customer information, quantities, prices and order statuses.

The objective is to build an automated data processing pipeline that:

- Extracts raw order data from CSV files.
- Validates records and identifies invalid or duplicate data.
- Separates valid and rejected records.
- Transforms valid records and calculates order amounts.
- Generates analytics-ready Parquet output.
- Produces an execution summary in JSON format.
- Deploys processed outputs to Amazon S3.

The complete execution and deployment process is automated through GitHub Actions.

## Architecture

```text
                 Developer
                     |
                     |
              Git Push / PR
                     |
                     v
              GitHub Repository
                     |
                     v
              GitHub Actions
                     |
              +------+------+
              |             |
              v             |
         CI - Test Job      |
              |             |
         Install Python     |
         Dependencies       |
              |             |
         Run Pytest         |
         Coverage Report    |
              |             |
              v             |
         Tests Successful?  |
              |             |
              +-------------+
                     |
                     v
              CD - Deploy Job
              (Push to main only)
                     |
                     v
              Execute Python ETL
                     |
              +------+------+
              |             |
              v             v
          orders.parquet  pipeline_summary.json
              |             |
              +------+------+
                     |
                     v
              AWS OIDC Authentication
                     |
                     v
                 AWS IAM Role
                     |
                     v
                 Amazon S3
                 processed/
```

## CI/CD Implementation

### 1. Continuous Integration (CI)

Implemented using GitHub Actions.

- Automatically triggers on pushes to the `main` branch.
- Executes on Pull Requests targeting `main`.
- Uses GitHub-hosted Ubuntu runners.
- Sets up Python 3.15.
- Installs project dependencies.
- Executes unit and integration tests using Pytest.
- Generates test coverage reports.
- Acts as a quality gate before deployment.

### 2. Continuous Deployment (CD)

Implemented as a separate job within the same GitHub Actions workflow.

- Runs only after the CI test job succeeds.
- Deploys only when code is pushed to the `main` branch.
- Checks out the repository.
- Sets up the Python environment.
- Installs dependencies.
- Executes the Python ETL pipeline.
- Generates processed Parquet and JSON outputs.
- Authenticates with AWS using OIDC.
- Uploads the generated outputs to Amazon S3.

### 3. Secure AWS Authentication using OIDC

Integrated GitHub Actions with AWS IAM using OpenID Connect.

- Configured GitHub as an OIDC identity provider in AWS.
- Created an IAM role for GitHub Actions.
- Configured a trust policy restricted to the project repository and `main` branch.
- Granted the role the required S3 upload permissions.
- Used `aws-actions/configure-aws-credentials` to assume the IAM role.
- Verified the AWS identity using AWS STS.

No long-term AWS access keys are stored in GitHub repository secrets.

### 4. Amazon S3 Deployment

The deployment job uploads two processed output files to Amazon S3.

| File | Description |
|---|---|
| `orders.parquet` | Transformed order dataset |
| `pipeline_summary.json` | ETL execution summary |

S3 destination:

```text
s3://<your-s3-bucket>/processed/
```

AWS Region: `ap-south-1` (Mumbai)

## ETL Pipeline

The Python ETL pipeline consists of the following stages:

| Stage | Implementation |
|---|---|
| Extraction | Reads order data from CSV |
| Validation | Checks required fields, duplicates and invalid values |
| Rejection Handling | Separates rejected records with rejection reasons |
| Transformation | Converts dates and calculates order amounts |
| Revenue Calculation | Calculates recognized revenue for completed orders |
| Output Generation | Saves processed records in Parquet format |
| Reporting | Generates a JSON execution summary |

### Sample Pipeline Results

The current sample dataset produces the following results:

| Metric | Result |
|---|---:|
| Input Records | 8 |
| Valid Records | 8 |
| Rejected Records | 0 |
| Completed Orders | 6 |
| Total Order Amount | ₹93,500 |
| Recognized Revenue | ₹88,000 |

## Automated Testing

The project includes unit and integration tests using Pytest.

| Test Area | Test Cases |
|---|---:|
| Extraction | 4 |
| Validation | 10 |
| Transformation | 5 |
| Integration Pipeline | 1 |
| **Total** | **20** |

Latest local test execution:

```text
20 passed
95% overall code coverage
```

Test execution command:

```bash
python -m pytest -v --cov=src --cov-report=term-missing
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python 3.15 |
| Data Processing | Pandas, NumPy |
| Data Formats | CSV, Parquet, JSON |
| Data Validation | Pandera |
| Testing | Pytest, Pytest-Cov |
| CI/CD | GitHub Actions |
| Cloud Platform | AWS |
| Cloud Storage | Amazon S3 |
| Authentication | AWS IAM, GitHub OIDC |
| AWS CLI | AWS CLI |
| Version Control | Git, GitHub |

## Project Structure

```text
CICD-GitHub-Actions-AWS/
│
├── .github/
│   └── workflows/
│       └── cicd.yml
│
├── assets/
│   └── readme-banner.png
│
├── data/
│   ├── raw/
│   │   └── orders.csv
│   │
│   └── processed/
│       ├── orders.parquet
│       └── pipeline_summary.json
│
├── src/
│   ├── ingestion/
│   │   └── extract.py
│   │
│   ├── transformation/
│   │   ├── __init__.py
│   │   └── transform.py
│   │
│   ├── validation/
│   │   ├── __init__.py
│   │   └── validate.py
│   │
│   ├── reporting/
│   │   └── save_output.py
│   │
│   └── pipeline.py
│
├── tests/
│   ├── unit/
│   │   ├── test_extraction.py
│   │   ├── test_validation.py
│   │   └── test_transformation.py
│   │
│   └── integration/
│       └── test_pipeline.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## GitHub Actions Workflow

Workflow file:

```text
.github/workflows/cicd.yml
```

The workflow contains two independent jobs:

| Job | Responsibility |
|---|---|
| `test` | Install dependencies and execute automated tests |
| `deploy` | Execute ETL and deploy outputs to AWS S3 |

Job dependency:

```yaml
needs: test
```

Deployment condition:

```yaml
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```

This ensures that deployment takes place only after successful testing and only for pushes to the `main` branch.

## Verification and Results

The complete CI/CD workflow has been successfully executed and verified.

- GitHub Actions CI job completed successfully.
- GitHub Actions CD job completed successfully.
- Python ETL pipeline executed successfully.
- AWS OIDC authentication succeeded.
- AWS STS identity verification succeeded.
- Both processed output files were uploaded to Amazon S3.
- S3 Console verified the presence of both objects in the `processed/` folder.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Designing CI/CD workflows using GitHub Actions.
- Configuring workflow triggers, jobs, steps and dependencies.
- Implementing conditional deployment.
- Automating Python testing and code coverage.
- Integrating GitHub Actions with AWS.
- Implementing secure cloud authentication using OIDC.
- Configuring IAM trust policies and least-privilege permissions.
- Automating ETL execution and S3 deployment.
- Applying CI/CD and DevOps practices to data engineering workloads.

---

<p align="center">
  <b>Repository:</b>
  <a href="https://github.com/wadhwarochak/CICD-GitHub-Actions-AWS">CICD-GitHub-Actions-AWS</a>
</p>

<p align="center">
  <b>Focus:</b> GitHub Actions | CI/CD | AWS | OIDC | Python ETL | Amazon S3
</p>
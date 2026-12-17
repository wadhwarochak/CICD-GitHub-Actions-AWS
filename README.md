
<p align="center">
  <img src="assets/readme-banner.png" width="100%" alt="AWS Data Engineering CI/CD Automation">
</p>

<h1 align="center">AWS Data Engineering CI/CD Automation</h1>

<p align="center">
  Automating Data Pipelines with GitHub Actions and AWS
</p>
# AWS Data Engineering CI/CD Automation

### Automating Data Pipelines with GitHub Actions and AWS

A hands-on Data Engineering and DevOps project demonstrating how **GitHub Actions** can automate the development, testing, deployment and execution of data pipelines on AWS.

The project focuses on building production-style CI/CD workflows for data engineering workloads using Python, GitHub Actions and AWS services.

---

## Project Overview

Modern data engineering teams need reliable automation to validate code, test data pipelines, deploy ETL scripts and execute data processing workflows.

This project demonstrates an automated CI/CD framework for an e-commerce data processing pipeline.

The pipeline processes customer order data, performs data quality checks, transforms datasets and prepares analytics-ready outputs.

GitHub Actions acts as the central orchestration platform, automating the complete development and deployment lifecycle.

## Business Use Case

An e-commerce company receives order data containing customer information, products, quantities, prices and order statuses.

The objective is to build an automated data pipeline that:

- Ingests raw order data from CSV files.
- Validates incoming datasets.
- Identifies duplicate and invalid records.
- Performs data transformations.
- Generates analytics-ready Parquet datasets.
- Validates processed data using SQL.
- Stores raw and processed datasets in AWS S3.

The complete pipeline will be automated using GitHub Actions and AWS services.

## Architecture

```text
             Developer
                 |
                 | Git Push / Pull Request
                 v
          GitHub Repository
                 |
                 v
          GitHub Actions
                 |
          +------+------+
          |             |
          v             v
      Code Quality   Automated Tests
          |             |
          +------+------+
                 |
                 v
          Data Validation
                 |
                 v
          AWS Authentication
              (OIDC)
                 |
                 v
             Amazon S3
             Raw Data
                 |
                 v
             AWS Glue
             ETL Jobs
                 |
                 v
             Amazon S3
          Processed Data
                 |
                 v
             Amazon Athena
          SQL Data Validation
                 |
                 v
          Execution Reports
```

*Architecture represents the planned end-to-end implementation. Components will be added incrementally.*

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Data Formats | CSV, Parquet |
| Data Validation | Pandera |
| Testing | Pytest, Pytest-Cov |
| CI/CD | GitHub Actions |
| Cloud | AWS |
| Storage | Amazon S3 |
| ETL | AWS Glue |
| Query Engine | Amazon Athena |
| Security | AWS IAM, GitHub OIDC |
| Infrastructure | AWS CloudFormation |
| Version Control | Git, GitHub |
| Scripting | Bash, AWS CLI |

## GitHub Actions – Key Learning Objectives

A major objective of this project is to explore GitHub Actions beyond basic workflow execution.

The following capabilities will be implemented:

| GitHub Actions Concept | Practical Implementation |
|---|---|
| Workflow Triggers | Push, Pull Request, Manual |
| Events | Event-based automation |
| Runners | GitHub-hosted runners |
| Jobs and Steps | Workflow execution |
| Job Dependencies | needs |
| Conditional Execution | if expressions |
| Environment Variables | Workflow configuration |
| Secrets | Secure credentials |
| OIDC Authentication | Secure AWS access |
| Matrix Strategy | Multi-version testing |
| Caching | Python dependency caching |
| Artifacts | Test reports and pipeline outputs |
| Scheduled Workflows | Periodic pipeline execution |
| Reusable Workflows | Shared CI/CD logic |
| Composite Actions | Reusable automation steps |
| Environments | Development, QA and Production |
| Deployment Approvals | Controlled production releases |
| Concurrency | Prevent conflicting executions |

## Project Structure

```text
CICD-GitHub-Actions-AWS/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       ├── data-validation.yml
│       ├── aws-deployment.yml
│       ├── etl-execution.yml
│       └── scheduled-pipeline.yml
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── ingestion/
│   ├── transformation/
│   ├── validation/
│   └── reporting/
│
├── aws/
│   ├── glue/
│   ├── athena/
│   └── cloudformation/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── data_quality/
│
├── sql/
├── scripts/
├── config/
├── reports/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Implementation Roadmap

### Phase 1 – Project Setup and Python Environment
- Repository initialization.
- Python virtual environment.
- Dependency management.
- Project directory structure.

### Phase 2 – Data Engineering Pipeline
- CSV data ingestion.
- Data schema validation.
- Duplicate and null detection.
- Data transformation.
- Parquet generation.
- Rejected-record handling.

### Phase 3 – Automated Testing
- Python unit testing.
- Integration testing.
- Data quality testing.
- Test coverage reporting.

### Phase 4 – GitHub Actions CI
- Workflow configuration.
- Push and Pull Request triggers.
- Automated Python testing.
- Data validation workflows.
- Dependency caching.
- Workflow artifacts and reports.

### Phase 5 – AWS Integration
- AWS IAM configuration.
- GitHub Actions OIDC authentication.
- S3 data storage.
- AWS Glue ETL jobs.
- Athena SQL validation.
- CloudWatch execution monitoring.

### Phase 6 – Continuous Deployment
- Automated ETL deployment.
- AWS infrastructure deployment.
- Environment-based releases.
- Manual production approvals.
- Reusable workflows and composite actions.

### Phase 7 – Advanced Automation
- Scheduled pipeline execution.
- Incremental data processing.
- Failure handling and recovery.
- Execution reporting.
- Production-style CI/CD implementation.

## Local Setup

### Prerequisites

- Python 3.15.1 (local development environment)
- Git
- GitHub account

AWS CLI and an AWS account will be required for the cloud integration phases.

### Clone Repository

```bash
git clone https://github.com/wadhwarochak/CICD-GitHub-Actions-AWS.git

cd CICD-GitHub-Actions-AWS
```

### Create Virtual Environment

```bash
python -m venv venv

source venv/Scripts/activate
```

### Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

## Current Implementation Status

| Component | Status |
|---|---|
| Repository Setup | Completed |
| Python Environment | Completed |
| Dependency Configuration | Completed |
| Sample E-commerce Dataset | Completed |
| CSV Extraction Module | Completed |
| Data Validation | Planned |
| Data Transformation | Planned |
| Automated Testing | Planned |
| GitHub Actions CI | Planned |
| AWS Integration | Planned |
| Continuous Deployment | Planned |

## Project Goals

By completing this project, the objective is to gain practical experience in:

- Designing CI/CD pipelines using GitHub Actions.
- Automating data engineering workflows.
- Implementing automated data quality checks.
- Integrating GitHub Actions with AWS.
- Deploying and executing cloud-based ETL pipelines.
- Applying DevOps practices to data engineering workloads.

---

**Repository:** [CICD-GitHub-Actions-AWS](https://github.com/wadhwarochak/CICD-GitHub-Actions-AWS)

**Focus:** GitHub Actions | CI/CD | AWS | Data Engineering | Python Automation
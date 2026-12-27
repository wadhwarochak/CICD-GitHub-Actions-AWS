# CI/CD Automation with GitHub Actions and AWS S3

<p align="center">
  <img src="assets/cicd-github-actions-aws-banner.png" alt="CI/CD Automation with GitHub Actions and AWS" width="100%">
</p>

<h1 align="center">CI/CD Automation with GitHub Actions and AWS S3</h1>

<p align="center">
  <strong>Build · Test · Package · Deploy · Promote · Rollback</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/CI%2FCD-GitHub_Actions-blue" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Language-Python-blue" alt="Python">
  <img src="https://img.shields.io/badge/Testing-Pytest-green" alt="Pytest">
  <img src="https://img.shields.io/badge/Cloud-AWS-orange" alt="AWS">
  <img src="https://img.shields.io/badge/Authentication-OIDC-success" alt="OIDC">
  <img src="https://img.shields.io/badge/Deployment-Dev%20%7C%20Staging%20%7C%20Production-purple" alt="Environments">
</p>

---

## About

An end-to-end CI/CD automation project demonstrating how to build, test, package and deploy a Python application using **GitHub Actions and AWS**.

The pipeline integrates automated testing, build artifact management, secure AWS authentication through OpenID Connect (OIDC), and multi-environment deployment to Amazon S3.

It demonstrates a practical release workflow covering Dev, Staging and Production environments, including manual promotion and production approval.

## Project Overview

The project automates the application delivery lifecycle:

- Continuous Integration using GitHub Actions.
- Automated Python testing using Pytest.
- Application packaging into a ZIP artifact.
- GitHub Actions artifact storage.
- Secure AWS authentication using IAM OIDC federation.
- Automatic deployment to Dev.
- Manual promotion to Staging and Production.
- Production deployment approval.
- Commit-based release management and rollback support.

## Architecture

```text
                 Developer
                     |
                     v
              GitHub Repository
                     |
                     v
              GitHub Actions
                     |
             +-------+--------+
             |                |
             v                v
       Checkout Code     Install Dependencies
             |                |
             +-------+--------+
                     |
                     v
                Run Pytest
                     |
                     v
              Build application.zip
                     |
                     v
           Upload GitHub Artifact
                     |
          +----------+-----------+
          |          |           |
          v          v           v
         DEV       STAGING      PROD
       Automatic   Manual     Approval
          |          |           |
          +----------+-----------+
                     |
                     v
               AWS IAM OIDC
                     |
                     v
                Amazon S3
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and build automation |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code repository |
| GitHub Actions | CI/CD orchestration |
| GitHub Artifacts | Build artifact storage |
| GitHub Environments | Environment protection and approvals |
| AWS IAM | Identity and access management |
| AWS OIDC | Secure GitHub-to-AWS authentication |
| Amazon S3 | Deployment artifact storage |

## Key Features

### 1. Continuous Integration

- Automated workflow execution on code changes.
- Python environment setup.
- Dependency installation.
- Automated Pytest execution.
- Build package generation.
- Artifact upload to GitHub Actions.

### 2. Automated Testing

- Pytest-based test automation.
- Successful test execution required before deployment.
- Failed test scenarios prevent successful pipeline completion.
- Test execution integrated into the CI workflow.

### 3. Build and Artifact Management

- Application packaged as `application.zip`.
- Build artifact uploaded to GitHub Actions.
- Artifact reused for subsequent environment promotions.
- Release identified using the source commit SHA.

### 4. Secure AWS Authentication

- GitHub Actions authenticates using AWS IAM OIDC federation.
- No long-lived AWS access keys stored in GitHub Secrets.
- IAM role assumed by authorized GitHub Actions jobs.
- AWS deployment performed using temporary credentials.

### 5. Multi-Environment Deployment

| Environment | Deployment Method | S3 Prefix |
|---|---|---|
| Dev | Automatic on push to main | `dev/` |
| Staging | Manual promotion | `staging/` |
| Production | Manual promotion with approval | `prod/` |

### 6. Release Promotion

The promotion workflow reuses an existing successful build artifact instead of rebuilding the application for every environment.

Before deployment, it validates:

- Source workflow run ID.
- Successful source workflow completion.
- Source branch.
- Matching source commit SHA.
- Availability of the original build artifact.

### 7. Production Approval

- Production deployment protected through GitHub Environments.
- Required reviewer configured.
- Deployment waits for approval before proceeding.
- Production release is verified after deployment.

### 8. Release Management and Rollback

- Every release is stored under a commit-specific S3 path.
- Earlier release packages remain identifiable.
- Previous successful releases can be promoted again, subject to artifact availability.
- S3 bucket versioning is enabled.

## AWS Configuration

| Configuration | Value |
|---|---|
| Cloud Provider | Amazon Web Services |
| Region | `ap-south-1` (Mumbai) |
| S3 Bucket | `github-cicd-actions-aws-wadhwarochak` |
| IAM Role | `GitHubActions-CICD-S3-Deploy-Role` |
| Authentication | GitHub OIDC |
| Storage | Amazon S3 |

### S3 Deployment Structure

```text
s3://<bucket>/
│
├── dev/
│   └── <commit-sha>/
│       └── application.zip
│
├── staging/
│   └── <commit-sha>/
│       └── application.zip
│
└── prod/
    └── <commit-sha>/
        └── application.zip
```

## GitHub Environments

Three GitHub Environments are configured:

| Environment | Configuration |
|---|---|
| dev | Automatic deployment |
| staging | Manual deployment |
| prod | Required reviewer protection |

Environment variables:

- `S3_BUCKET`
- `S3_PREFIX`

## Project Execution Evidence

The following screenshots demonstrate successful execution of the CI/CD pipeline and deployment across all three AWS environments.

### 1. Continuous Integration — Build and Test

Successful workflow execution, automated testing, application packaging and artifact upload.

![CI Pipeline Success](assets/screenshots/01-ci-pipeline-success.png)

### 2. Automatic Deployment — Dev

Successful AWS OIDC authentication, S3 deployment and deployment verification.

![Dev Deployment](assets/screenshots/02-dev-deployment.png)

### 3. Manual Release Promotion — Staging

Successful source artifact validation, artifact download, AWS authentication and Staging deployment.

![Staging Deployment](assets/screenshots/03-staging-deployment.png)

### 4. Production Deployment Approval Event

Evidence of the production deployment approval recorded by GitHub.

![Production Approval Event](assets/screenshots/04-production-approval-event.png)

### 5. Production Environment Protection Configuration

GitHub Environment configuration showing required reviewers and production deployment protection.

![Production Approval Configuration](assets/screenshots/05-production-approval-config.png)

### 6. Production Deployment Verification

Successful Production release promotion and S3 deployment verification.

![Production Deployment](assets/screenshots/06-production-deployment.png)

## Validation Results

The project successfully demonstrated:

- Automated CI workflow execution.
- Successful Pytest execution.
- Deliberately failing test scenario and pipeline validation.
- Application ZIP generation.
- GitHub Actions artifact upload.
- AWS OIDC authentication.
- Automatic Dev deployment.
- Manual Staging promotion.
- Production deployment approval.
- Successful Production deployment.
- S3 deployment verification.

## Security Considerations

- AWS authentication uses OIDC federation rather than long-lived access keys.
- S3 Block Public Access is enabled.
- S3 default encryption uses SSE-S3.
- S3 bucket versioning is enabled.
- Production deployments use GitHub Environment protection.
- The current IAM role uses `AmazonS3FullAccess` for this learning POC. Replace it with bucket-specific least-privilege permissions before production use.
- GitHub Actions artifacts are retained for seven days in this project. Long-term rollback requires retaining release artifacts separately.

## Rollback Procedure

Each deployment is stored under a commit-specific S3 prefix.

To roll back:

1. Identify the previously deployed successful commit SHA.
2. Locate its original successful GitHub Actions workflow run.
3. Confirm the original build artifact is still available.
4. Open the GitHub Actions workflow.
5. Select the `prod` target environment.
6. Provide the previous successful run ID and matching full commit SHA.
7. Submit the workflow and obtain production approval.
8. Verify the restored release in the Production S3 prefix.

## Repository Structure

```text
CICD-GitHub-Actions-AWS/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   └── main.py
│
├── tests/
│   └── test_main.py
│
├── scripts/
│   └── build.py
│
├── docs/
│   └── DEPLOYMENT.md
│
├── assets/
│   ├── cicd-github-actions-aws-banner.png
│   └── screenshots/
│       ├── 01-ci-pipeline-success.png
│       ├── 02-dev-deployment.png
│       ├── 03-staging-deployment.png
│       ├── 04-production-approval-event.png
│       ├── 05-production-approval-config.png
│       └── 06-production-deployment.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Learning Outcomes

This project demonstrates practical experience in:

- CI/CD pipeline design and implementation.
- GitHub Actions workflow automation.
- Python application testing and packaging.
- Git branching and pull request validation.
- Build artifact management.
- AWS IAM and OIDC federation.
- Secure cloud authentication.
- Amazon S3 deployment automation.
- Multi-environment release management.
- Production approval workflows.
- Deployment verification and rollback planning.

## Future Enhancements

- Replace broad IAM permissions with least-privilege policies.
- Add automated security and dependency scanning.
- Introduce application versioning and release tagging.
- Extend deployment verification with integration tests.
- Add notifications for deployment success and failure.
- Consider long-term artifact retention for rollback.

## Project Links

**GitHub Repository:**
https://github.com/wadhwarochak/CICD-GitHub-Actions-AWS

**GitHub Actions:**
https://github.com/wadhwarochak/CICD-GitHub-Actions-AWS/actions

**Deployment Guide:**
[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

---

<p align="center">
  <strong>Build. Test. Deploy. Promote with Confidence.</strong>
</p>
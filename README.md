
# CI/CD Automation with GitHub Actions and AWS S3

## Project Overview

This project demonstrates an end-to-end CI/CD pipeline using GitHub Actions, Python, AWS IAM OIDC federation, and Amazon S3.

The pipeline automates application testing, build packaging, artifact management, and deployment across Dev, Staging, and Production environments.

## Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
GitHub Actions CI
   |
   +--> Checkout Source Code
   |
   +--> Install Python Dependencies
   |
   +--> Run Pytest
   |
   +--> Build application.zip
   |
   +--> Upload GitHub Artifact
             |
             v
       Deployment Pipeline
             |
             +--> Dev (Automatic)
             |
             +--> Staging (Manual)
             |
             +--> Production (Manual Approval)
                       |
                       v
                  AWS S3 Bucket
```

## Technology Stack

| Technology | Purpose |
|---|---|
| GitHub | Source code management |
| GitHub Actions | CI/CD automation |
| Python 3.12 | Application and build scripts |
| Pytest | Automated testing |
| GitHub Artifacts | Build artifact storage |
| AWS IAM OIDC | Secure AWS authentication |
| Amazon S3 | Deployment artifact storage |
| Git | Branching and version control |

## Repository Structure

```text
CICD-GitHub-Actions-AWS/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   └── main.py
├── tests/
│   └── test_main.py
├── scripts/
│   └── build.py
├── docs/
├── requirements.txt
├── .gitignore
└── README.md
```

## CI Pipeline

The CI workflow performs:

1. Checkout source code.
2. Set up Python 3.12.
3. Install dependencies.
4. Execute automated Pytest tests.
5. Build `application.zip`.
6. Upload the package as a GitHub Actions artifact.

The build artifact is retained for seven days.

## AWS Authentication

GitHub Actions authenticates with AWS using OpenID Connect (OIDC).

The workflow assumes the IAM role:

`GitHubActions-CICD-S3-Deploy-Role`

No long-lived AWS access keys are stored in GitHub Secrets.

AWS Region: `ap-south-1` (Mumbai).

## Deployment Strategy

| Environment | Trigger | S3 prefix |
|---|---|---|
| Dev | Automatic push to main | `dev/` |
| Staging | Manual workflow dispatch | `staging/` |
| Production | Manual workflow dispatch with approval | `prod/` |

All environments use the same S3 bucket, configured through GitHub Environment variables.

Required variables:

- `S3_BUCKET`
- `S3_PREFIX`

## Release Management

Each deployment uses the source commit SHA as its release identifier.

Example:

```text
s3://<bucket>/
├── dev/<commit-sha>/application.zip
├── staging/<commit-sha>/application.zip
└── prod/<commit-sha>/application.zip
```

Staging and Production promotions reuse an existing successful GitHub Actions build artifact.

The promotion workflow validates:

- Source workflow run ID.
- Successful workflow completion.
- Source branch (`main`).
- Matching commit SHA.

## GitHub Environments

Three GitHub Environments are configured:

- `dev`: Automatic deployment.
- `staging`: Manual deployment.
- `prod`: Manual deployment with required reviewer protection.

## Rollback Procedure

Each deployment is stored under a commit-specific S3 prefix. This preserves earlier releases.

To roll back:

1. Identify the previously deployed successful commit SHA.
2. Locate its original successful GitHub Actions run.
3. Confirm its `application-package` artifact is still available.
4. Open Actions → Continuous Integration and Deployment → Run workflow.
5. Select `prod`.
6. Enter the previous successful run ID and matching full commit SHA.
7. Submit the workflow and obtain production approval.
8. Verify the restored release in the production S3 prefix.

**Note:** GitHub build artifacts are retained for seven days in this project. A promotion using this workflow requires the source artifact to remain available. For longer-term rollback, retain release artifacts in S3 or extend artifact retention.

## Security Considerations

- AWS authentication uses OIDC rather than long-lived access keys.
- S3 Block Public Access is enabled.
- S3 default encryption uses SSE-S3.
- S3 bucket versioning is enabled.
- Production deployments use GitHub Environment protection.
- The current IAM role uses `AmazonS3FullAccess` for this learning POC. Replace it with bucket-specific least-privilege permissions before production use.

## Validation Results

The project successfully demonstrated:

- Automated CI execution.
- Passing and deliberately failing test scenarios.
- Build artifact generation and upload.
- AWS OIDC role assumption.
- Automatic Dev deployment.
- Manual Staging promotion.
- Production deployment with approval.
- S3 deployment verification.

## Learning Outcomes

- GitHub Actions workflow design.
- CI/CD pipeline automation.
- Git branching and pull request validation.
- Automated testing integration.
- Build artifact management.
- AWS OIDC federation.
- IAM role configuration.
- Multi-environment deployment.
- Production approval gates.
- Release management and rollback planning.

## Project Repository

https://github.com/wadhwarochak/CICD-GitHub-Actions-AWS

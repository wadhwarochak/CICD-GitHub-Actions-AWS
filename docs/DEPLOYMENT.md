
# Deployment and Operations Guide

## 1. Prerequisites

- GitHub repository access.
- AWS account.
- AWS IAM OIDC identity provider for GitHub Actions.
- IAM role: `GitHubActions-CICD-S3-Deploy-Role`.
- S3 deployment bucket in `ap-south-1`.
- GitHub Environments: dev, staging, prod.

## 2. AWS Configuration

The IAM role must trust the GitHub OIDC provider:

`token.actions.githubusercontent.com`

The trust policy must permit the required repository subjects for:

- Main branch.
- Dev environment.
- Staging environment.
- Prod environment.

The role must have the required S3 deployment permissions.

## 3. S3 Configuration

Bucket:

`github-cicd-actions-aws-wadhwarochak`

Region:

`ap-south-1`

Security settings:

- Block all public access.
- Bucket versioning enabled.
- SSE-S3 default encryption.

## 4. GitHub Environment Configuration

Configure these variables in each environment:

| Variable | Dev | Staging | Prod |
|---|---|---|---|
| S3_BUCKET | Project bucket | Project bucket | Project bucket |
| S3_PREFIX | dev | staging | prod |

Production must have its required reviewer protection enabled.

## 5. Automatic Dev Deployment

1. Merge changes into `main`.
2. GitHub Actions runs Build and Test.
3. The application package is generated.
4. The artifact is uploaded to GitHub Actions.
5. The Dev job downloads the artifact.
6. AWS credentials are obtained through OIDC.
7. The ZIP file is uploaded to the Dev S3 prefix.
8. The workflow verifies the uploaded object.

## 6. Manual Staging Deployment

1. Open GitHub Actions.
2. Select the Continuous Integration and Deployment workflow.
3. Click Run workflow.
4. Select branch `main`.
5. Select environment `staging`.
6. Supply the successful source run ID.
7. Supply the matching 40-character source commit SHA.
8. Start the workflow.
9. Verify the uploaded artifact in S3.

## 7. Manual Production Deployment

Follow the Staging procedure, selecting `prod`.

The workflow pauses at the GitHub production environment protection gate.

An authorized reviewer must approve the deployment before it proceeds.

Verify the final object under the `prod` S3 prefix.

## 8. Rollback

Use the previous successful source run ID and matching commit SHA to promote the previous build to Production.

The original artifact must still be available in GitHub Actions.

If the artifact has expired, recover a retained copy from S3 or rebuild from the corresponding source commit and validate it before promotion.

## 9. Troubleshooting

### AWS OIDC authentication failure

Check:

- OIDC provider URL.
- Audience: `sts.amazonaws.com`.
- Actual GitHub `sub` claim.
- IAM role trust policy.
- Job permission `id-token: write`.

### Artifact not found

Check:

- Source run ID.
- Artifact name: `application-package`.
- Source run completion and success.
- Artifact retention period.

### S3 deployment failure

Check:

- Bucket name and region.
- GitHub Environment variables.
- IAM S3 permissions.
- AWS role assumption.
- S3 object path.

### Production deployment waiting

Check the GitHub `prod` environment protection rules and obtain reviewer approval.

## 10. Operational Notes

- The workflow uses commit-specific S3 paths.
- GitHub Actions artifacts are retained for seven days.
- S3 bucket versioning is enabled.
- Production deployments require approval.
- The POC IAM policy should be narrowed to bucket-specific access before production adoption.

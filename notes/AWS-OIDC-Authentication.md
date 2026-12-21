# AWS OIDC Authentication – Project Notes

## What is OIDC?
OpenID Connect (OIDC) is an identity layer built on OAuth 2.0. In this project, GitHub Actions uses OIDC to request temporary AWS credentials rather than relying on long-lived AWS access keys stored in GitHub.

## Authentication flow

1. The GitHub Actions workflow requests an OIDC token.
2. AWS STS validates the token against the configured GitHub OIDC identity provider and the IAM role's trust policy.
3. If the claims satisfy the trust policy, STS issues temporary credentials.
4. The workflow uses those credentials to call permitted AWS services, including S3.

## Configuration in this project
- OIDC provider URL: `https://token.actions.githubusercontent.com`
- Audience: `sts.amazonaws.com`
- AWS region: `ap-south-1`
- IAM role: `GitHubActions-ETL-CICD-Role`
- GitHub Actions permission: `id-token: write`

## Workflow configuration
The workflow grants the permissions required to read repository contents and request an OIDC token:

```yaml
permissions:
  contents: read
  id-token: write
```

The AWS credentials action assumes the IAM role:

```yaml
- name: Configure AWS credentials
  uses: aws-actions/configure-aws-credentials@v4
  with:
    role-to-assume: arn:aws:iam::<AWS_ACCOUNT_ID>:role/GitHubActions-ETL-CICD-Role
    aws-region: ap-south-1
```

The account ID placeholder above is intentional. Use the actual role ARN in the workflow; do not publish account-specific identifiers in general-purpose notes unless needed.

## Verify the assumed identity
The workflow runs:

```bash
aws sts get-caller-identity
```

This confirms which AWS identity the job is using.

## Security benefits
- No long-term AWS access keys need to be stored in GitHub repository secrets.
- Credentials are temporary.
- The IAM trust policy can restrict which repository and branch may assume the role.
- IAM permissions can be limited to the required S3 actions.

## Important
The trust policy must match the OIDC claims GitHub actually sends. In this project, the trust policy was adjusted to match the repository's observed subject claim. Avoid changing the subject condition casually; a mismatch causes role assumption to fail.

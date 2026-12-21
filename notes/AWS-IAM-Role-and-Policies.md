# AWS IAM Role and Policies – Project Notes

## IAM role purpose
The role `GitHubActions-ETL-CICD-Role` allows the GitHub Actions deployment job to access AWS after successful OIDC authentication.

## Trust policy
The role's trust policy determines who can assume the role. It trusts GitHub's OIDC identity provider and checks the token audience and subject.

The project trust policy was restricted to the intended GitHub repository and `main` branch using the subject claim observed during workflow debugging.

Do not replace the configured subject condition with a broad wildcard without a clear security reason.

## S3 permissions
The role has an inline policy named:

`GitHubActions-ETL-S3-Upload-Policy`

The policy grants the permissions needed for the workflow's S3 upload:
- `s3:ListBucket` on the bucket.
- `s3:PutObject` on objects in the bucket.
- `s3:AbortMultipartUpload` on objects in the bucket.

The policy is scoped to the project bucket and its objects.

## S3 destination
- Region: `ap-south-1` (Mumbai)
- Bucket: the project-specific S3 bucket
- Prefix: `processed/`

Files uploaded:
- `processed/orders.parquet`
- `processed/pipeline_summary.json`

## Least privilege
The deployment role should have only the permissions required by the workflow. The current upload policy does not grant public access or object deletion permissions.

## Troubleshooting checklist
If AWS role assumption fails:
1. Confirm `id-token: write` is present in workflow permissions.
2. Confirm the role ARN is correct.
3. Confirm the OIDC provider URL and audience.
4. Check the IAM role trust policy's `aud` and `sub` conditions.
5. Check the GitHub repository and branch in the subject claim.

If S3 upload fails:
1. Confirm the assumed role identity with `aws sts get-caller-identity`.
2. Confirm the bucket name and region.
3. Check the IAM policy's bucket and object resource ARNs.
4. Confirm the upload destination prefix.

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

## Key Features

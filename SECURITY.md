# Security Policy

## Supported Versions

Only the latest release on the main branch receives active security patches and dependency updates.

## Reporting a Vulnerability

Please **do not** report security vulnerabilities through public GitHub issues.

If you discover a security vulnerability, misconfiguration, or exposed credential, please report it privately via email to **info@ongunakay.com** with:
- A clear description of the vulnerability and potential impact
- Steps to reproduce or proof-of-concept details
- Affected component, file path, or infrastructure module

You will receive an acknowledgment within 48 hours and updates as remediation progresses.

## Secrets and credentials

Never commit secrets or credentials to this repository. That includes, but is not limited to:

- GCP service account keys or JSON credential files,
- `terraform.tfvars` files containing real project IDs or sensitive values,
- `.terraform/` provider binaries and state files,
- `.env` files, access tokens, and private keys.

Use `terraform/terraform.tfvars.example` as a template, keep real values in
local untracked files or CI secrets, and prefer
[Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation)
over long-lived service account keys.

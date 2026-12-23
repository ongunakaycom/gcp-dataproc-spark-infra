# Contributing to gcp-dataproc-spark-infra

Thank you for considering a contribution to this repository! This is a public, zero-billing reference architecture for Apache Spark on Google Cloud Dataproc.

## How to contribute

1. **Fork the repo** and create a feature branch from `main`.
2. **Make your changes** following the coding standards below.
3. **Run the verification commands** (see [Verification](#verification)).
4. **Open a pull request** against `main`. CI must be green before merge.
5. **Keep commits atomic** and follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `ci:`).

## Coding standards

### HCL / Terraform

- Never hardcode `project_id`, credentials, or service account emails.
- Every new variable in `terraform/variables.tf` must include `type`, `description`, and (where applicable) a `validation` block.
- Every new billable resource must include explicit teardown/cost protection (e.g., `idle_delete_ttl`, lifecycle expiration, `force_destroy`).
- Document intentional trade-offs inline if a demo convenience triggers a Checkov/tfsec warning.

### Python & Shell

- Target Python 3.9+ using standard library modules only (`json`, `sys`, `pathlib`, `argparse`).
- Shell scripts must start with `#!/usr/bin/env bash` and `set -euo pipefail`.

### Frontend (`docs/`)

- 100% static HTML/CSS/JS. No npm, bundlers, external runtime CDNs, or backend dependencies.
- Maintain semantic HTML5 landmarks, JSON-LD structured data, Open Graph tags, and `docs/llms.txt` parity whenever architecture facts change.
- Keep all UI copy strictly in English.

### Git

- Never commit `.terraform/`, `*.tfstate*`, `tfplan`, `plan.json`, or `terraform.tfvars`.
- Never commit live GCP credentials or keys.

## Verification

Run these locally before opening a PR (none require GCP credentials):

```bash
# 1. Terraform formatting & syntax validation
terraform fmt -check -recursive
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform validate

# 2. Terraform linting
tflint --init --config=.tflint.hcl
tflint --recursive --config=.tflint.hcl

# 3. Python helper & repository hygiene unit tests
python -m pytest tests -v

# 4. Pre-commit suite (if installed)
pre-commit run --all-files

# 5. Frontend local preview (static case study)
python -m http.server 8000 --directory docs
```

## Zero-billing invariant

This repository is a public reference architecture and interactive simulation. CI workflows and tests must **never** require live GCP credentials by default, and must **never** auto-execute `terraform apply`.

## Code of conduct

Please be respectful and constructive in issues, pull requests, and discussions.

## Security

Report vulnerabilities privately as described in [`SECURITY.md`](SECURITY.md). Do not open public issues for security concerns.

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).

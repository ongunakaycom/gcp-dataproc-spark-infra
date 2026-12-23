# GitHub Copilot instructions — gcp-dataproc-spark-infra

Mirror of `AGENTS.md`. Read `AGENTS.md` in the repository root for the full AI coding agent guidelines, verification commands, coding standards, and commit hygiene rules.

Summary:
- Repository: Terraform reference architecture for Apache Spark on Google Cloud Dataproc, with a zero-cost static case study in `docs/`.
- Zero-billing invariant: CI never requires live GCP credentials by default and never runs `terraform apply`.
- Verify locally: `terraform fmt -check -recursive`, `terraform -chdir=terraform init -backend=false && terraform -chdir=terraform validate`, `tflint --recursive --config=.tflint.hcl`, `python -m pytest tests -v`.
- Frontend (`docs/`): 100% static HTML/CSS/JS; no npm, bundlers, external runtime CDNs, or backend dependencies. Keep `docs/llms.txt` parity with `docs/index.html`.
- Conventional Commits; never commit `.terraform/`, `*.tfstate*`, `tfplan`, or `terraform.tfvars`.

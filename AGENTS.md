# AGENTS.md — AI Coding Agent Guidelines & Context

Compatible with: Claude Code (CLAUDE.md), Cursor (.cursorrules), GitHub Copilot Workspace, Windsurf, OpenAI Codex, and Devin.

## 1. Project identity & purpose

**Repository:** `ongunakaycom/gcp-dataproc-spark-infra`
**Author:** Ongun Akay (https://ongunakay.com)
**Live case study:** https://ongunakaycom.github.io/gcp-dataproc-spark-infra/
**License:** MIT

**Domain:** Infrastructure-as-Code (Terraform / HCL), Apache Spark on Google Cloud Dataproc, DevSecOps CI/CD, and zero-cost static case study (`docs/`).

**Core invariant:** This repository is a public, zero-billing reference architecture and interactive simulation. CI workflows and tests must never require live GCP credentials by default, and must never auto-execute `terraform apply`.

## 2. Repository architecture

### Backend / infrastructure (`terraform/`, `scripts/`, `tests/`)

- `terraform/versions.tf` & `terraform/providers.tf`: Terraform >= 1.5.0 and `hashicorp/google` ~> 8.12, plus `hashicorp/time` ~> 0.11.
- `terraform/main.tf`: Enables GCP APIs (dataproc, compute, iam), assigns `roles/dataproc.worker` to the Compute Engine default service account, provisions a Cloud Storage staging bucket with a 7-day lifecycle rule and `force_destroy = true`, and creates a Dataproc cluster (`e2-standard-4`, 1 master, 2 workers, 2-hour `idle_delete_ttl`).
- `terraform/variables.tf`: Enforces strict validation (region restricted to `us-east1` or `europe-west1`, project ID format, machine types, worker count 0–10).
- `scripts/submit_spark_pi.sh`: Idempotent Bash wrapper submitting `org.apache.spark.examples.SparkPi` via `gcloud dataproc jobs submit spark`.
- `scripts/check_plan_destroys.py`: Python CLI guard that parses `terraform show -json` plans or static PR diffs for destructive actions.
- `tests/test_check_plan_destroys.py`: pytest unit test suite covering safe, destructive, and malformed Terraform plan payloads.
- `.github/workflows/terraform-ci.yml`: 7-stage CI — `terraform fmt`, `terraform validate`, pytest, TFLint (Terraform + Google rulesets), Checkov (soft-fail), tfsec (soft-fail), Gitleaks secret scan, destructive-change guard, optional Workload Identity Federation (WIF) live planning.
- `.github/workflows/pages.yml`: Deploys `docs/` to GitHub Pages.

### Frontend / interactive case study (`docs/`)

- Pure vanilla HTML5, CSS3, and ES6+ JavaScript (`docs/index.html`, `docs/styles.css`, `docs/script.js`).
- Zero external build step: no npm, no bundlers, no external runtime CDNs, no backend dependencies.
- Deployed via `.github/workflows/pages.yml` to `https://ongunakaycom.github.io/gcp-dataproc-spark-infra/`.
- Features an SVG architecture flow and a deterministic typewriter terminal simulation (`#simulate` hash auto-trigger supported).
- Constraint: keep it 100% static, accessible (WCAG AA), and fast (Lighthouse 100 target).

## 3. Verification commands (run before finishing any task)

Agents modifying code must validate changes locally using the commands below. None require GCP credentials.

```bash
# 1. Terraform formatting & syntax validation (no GCP credentials required)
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
# open http://localhost:8000/ (or http://localhost:8000/#simulate to auto-start the simulation)
```

## 4. Coding standards & guardrails for AI agents

### HCL / Terraform conventions

- Never hardcode `project_id`, credentials, or service account emails.
- Every new variable in `terraform/variables.tf` must include `type`, `description`, and (where applicable) a `validation` block.
- Every new billable resource must include explicit teardown/cost protection (e.g., `idle_delete_ttl`, lifecycle expiration, `force_destroy`).
- Keep Checkov and tfsec advisories in mind; document intentional trade-offs inline if a demo convenience triggers a scanner warning.
- Do not modify `docs/index.html` facts without updating `docs/llms.txt`, `AGENTS.md`, and `README.md` to match.

### Python & Shell conventions

- Target Python 3.9+ using standard library modules only (`json`, `sys`, `pathlib`, `argparse`) so CI runs fast without heavy dependency trees.
- Shell scripts must start with `#!/usr/bin/env bash` and `set -euo pipefail`.

### Frontend (`docs/`) conventions

- Maintain semantic HTML5 landmarks (`<header>`, `<main>`, `<section>`, `<footer>`), JSON-LD structured data, Open Graph tags, and `llms.txt` parity whenever architecture facts change.
- Ensure all UI copy remains strictly in English.
- Do not introduce npm, bundlers, external runtime CDNs, or backend dependencies into `docs/`.

### Git & commit hygiene

- Follow Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `ci:`).
- Never commit `.terraform/`, `*.tfstate*`, `tfplan`, `plan.json`, or `terraform.tfvars`.
- Never commit live GCP credentials or keys.

## 5. Agent entry points

- `AGENTS.md` — this file: build, test, and architectural invariants.
- `CLAUDE.md` — root pointer that loads `@AGENTS.md` for Claude Code.
- `.github/copilot-instructions.md` — mirror of `AGENTS.md` for GitHub Copilot Workspace and PR reviews.
- `docs/llms.txt` — LLM-readable context summary for AI answer engines (ChatGPT, Perplexity, Google AI Overviews).
- `README.md` — end-to-end deployment instructions, IAM role matrix, CI/CD design, cost breakdown.

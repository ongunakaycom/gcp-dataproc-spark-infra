# CLAUDE.md — Claude Code entry point

This repository's AI agent instructions live in `AGENTS.md`. Load it before working on the codebase:

@AGENTS.md

Key rules:
- Zero-billing CI: no live GCP credentials by default, never auto-run `terraform apply`.
- Validate locally: `terraform fmt -check -recursive`, `terraform validate`, `tflint`, `python -m pytest tests -v`.
- Conventional Commits only; never commit `.terraform/`, `*.tfstate*`, `tfplan`, or `terraform.tfvars`.
- `docs/` is 100% static (no npm, bundlers, or external runtime CDNs); keep `docs/llms.txt` in sync with `docs/index.html`.

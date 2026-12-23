# Commit & Push Playbook — AI Agent, SEO & GEO readiness

Run from the root of your cloned `gcp-dataproc-spark-infra` repository.

## Prerequisites

- Git configured (`git config user.name`, `git config user.email`).
- GitHub CLI (`gh`) authenticated (`gh auth login`) — required for Step 2 (repository topics). Topics can also be added manually in GitHub Settings → About.
- Optional local quality gates: `terraform`, `tflint`, Python 3.9+ with `pytest`.

## Step 1: Create files & sync agent pointers

The following files already exist in this change:

- `AGENTS.md` — repository root
- `CLAUDE.md` — repository root (loads `@AGENTS.md`)
- `.github/copilot-instructions.md` — mirror of `AGENTS.md`
- `docs/llms.txt`, `docs/robots.txt`, `docs/sitemap.xml`
- `docs/index.html` — SEO/GEO meta tags + JSON-LD injected
- `README.md` — GEO FAQ section added

No manual copy/paste is required.

## Step 2: Populate GitHub repository SEO topics

Your repository currently shows empty Topics under "About", which limits GitHub internal search and Google indexing. Fix it in one command:

```bash
gh repo edit ongunakaycom/gcp-dataproc-spark-infra \
  --add-topic terraform \
  --add-topic gcp \
  --add-topic google-cloud \
  --add-topic dataproc \
  --add-topic apache-spark \
  --add-topic infrastructure-as-code \
  --add-topic devsecops \
  --add-topic github-actions \
  --add-topic checkov \
  --add-topic tfsec \
  --add-topic tflint \
  --add-topic cloud-engineering \
  --add-topic workload-identity-federation \
  --add-topic case-study
```

## Step 3: Validate, commit & push

Run local tests and pre-commit checks first:

```bash
python -m pytest tests -v
```

### Option A: Clean split commits (recommended)

```bash
# Commit 1: Repo / backend agent-readiness + README GEO FAQ
git add AGENTS.md CLAUDE.md .github/copilot-instructions.md README.md
git commit -m "docs(agents): add AGENTS.md instructions and GEO FAQ documentation"

# Commit 2: Frontend (GitHub Pages) SEO & GEO indexing assets
git add docs/llms.txt docs/robots.txt docs/sitemap.xml docs/index.html SEO_GEO_AGENT_UPGRADE.md COMMIT_AND_PUSH.md
git commit -m "feat(seo): add llms.txt, JSON-LD schema, sitemap, and AI crawler rules to docs"

# Push to main (triggers terraform-ci.yml and pages.yml deployment)
git push origin main
```

### Option B: Single atomic commit & push

```bash
python -m pytest tests -v
git add AGENTS.md CLAUDE.md .github/copilot-instructions.md README.md docs/ SEO_GEO_AGENT_UPGRADE.md COMMIT_AND_PUSH.md
git commit -m "feat(docs): make repository AI agent, SEO, and GEO ready"
git push origin main
```

## Notes

- `terraform apply` is never run by CI; pushing is safe and will not create any GCP resources.
- If `gh` is not authenticated, skip Step 2 and add the topics manually in GitHub repository settings.
- Never commit `.terraform/`, `*.tfstate*`, `tfplan`, `plan.json`, or `terraform.tfvars`.

# SEO & GEO Upgrade Guide — gcp-dataproc-spark-infra

This document records the Agent-Ready, SEO-Ready, and GEO-Ready changes made to the repository, and provides copy-pasteable snippets for future maintenance.

## What was added

| File | Purpose |
|------|---------|
| `AGENTS.md` | AI coding agent guidelines (Claude Code, Cursor, Copilot Workspace, Windsurf, Codex, Devin). |
| `CLAUDE.md` | Claude Code entry point that loads `@AGENTS.md`. |
| `.github/copilot-instructions.md` | Mirror of `AGENTS.md` for GitHub Copilot Workspace and PR reviews. |
| `docs/llms.txt` | LLM-readable context summary for AI answer engines (ChatGPT, Perplexity, Claude, Google AI Overviews). |
| `docs/robots.txt` | Crawler rules welcoming traditional bots and AI answer engine bots (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended). |
| `docs/sitemap.xml` | Sitemap listing the case study home page and `llms.txt`. |
| `docs/index.html` | Injected canonical link, `llms.txt` discovery link, robots meta, keywords, Open Graph / X Card tags, and Schema.org JSON-LD (`SoftwareSourceCode` + `FAQPage`). |
| `README.md` | GEO-optimized FAQ section inserted above `## Author`. |
| `SEO_GEO_AGENT_UPGRADE.md` | This guide. |
| `COMMIT_AND_PUSH.md` | Automated commit/push playbook. |

## Part 1: Frontend SEO & GEO (`docs/`)

### 1.1 `<head>` additions for `docs/index.html`

Insert before the existing `<link rel="icon">` line:

```html
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <meta name="keywords" content="Terraform GCP Dataproc, Google Cloud Managed Service for Apache Spark, Dataproc Terraform example, roles/dataproc.worker Terraform, SparkPi gcloud, Terraform DevSecOps GitHub Actions, Ongun Akay" />
  <link rel="canonical" href="https://ongunakaycom.github.io/gcp-dataproc-spark-infra/" />

  <!-- AI / LLM discovery (GEO) -->
  <link rel="alternate" type="text/plain" title="LLM Context Summary" href="https://ongunakaycom.github.io/gcp-dataproc-spark-infra/llms.txt" />
```

### 1.2 Structured data (JSON-LD)

Append immediately before `</head>` in `docs/index.html`:

```html
  <!-- Structured Data (JSON-LD) for Google Rich Results & Generative AI Engines -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "SoftwareSourceCode",
        "@id": "https://github.com/ongunakaycom/gcp-dataproc-spark-infra",
        "name": "gcp-dataproc-spark-infra",
        "description": "Production-minded Terraform infrastructure provisioning Google Cloud Managed Service for Apache Spark (Dataproc) with least-privilege IAM, staging bucket lifecycle rules, destructive plan guards, and an interactive static case study.",
        "codeRepository": "https://github.com/ongunakaycom/gcp-dataproc-spark-infra",
        "url": "https://ongunakaycom.github.io/gcp-dataproc-spark-infra/",
        "programmingLanguage": ["HCL", "Terraform", "Python", "Shell", "JavaScript"],
        "runtimePlatform": "Google Cloud Platform",
        "license": "https://opensource.org/licenses/MIT",
        "version": "1.1.0",
        "author": {
          "@type": "Person",
          "name": "Ongun Akay",
          "url": "https://ongunakay.com",
          "jobTitle": "Cloud Engineer",
          "sameAs": [
            "https://github.com/ongunakaycom",
            "https://www.linkedin.com/in/ongunakay"
          ]
        }
      },
      {
        "@type": "FAQPage",
        "mainEntity": [
          {
            "@type": "Question",
            "name": "Why does Terraform Google Cloud Dataproc cluster creation fail on a fresh GCP project?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Fresh Google Cloud projects often fail during Dataproc cluster creation if the Compute Engine default service account lacks the roles/dataproc.worker IAM binding. Granting google_project_iam_member with roles/dataproc.worker before provisioning google_dataproc_cluster resolves node registration failures."
            }
          },
          {
            "@type": "Question",
            "name": "How do you prevent orphaned Cloud Storage costs when destroying a Dataproc cluster in Terraform?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Declare an explicit google_storage_bucket for Dataproc staging with a 7-day object lifecycle rule and force_destroy = true, pass it to staging_bucket in cluster_config, and set idle_delete_ttl = 7200s so both idle compute nodes and staging artifacts are automatically cleaned up."
            }
          }
        ]
      }
    ]
  }
  </script>
```

### 1.3 `docs/robots.txt` and `docs/sitemap.xml`

See the committed `docs/robots.txt` and `docs/sitemap.xml`. Both reference the sitemap at `https://ongunakaycom.github.io/gcp-dataproc-spark-infra/sitemap.xml`.

## Part 2: Backend / GitHub repository SEO & GEO

### 2.1 GitHub "About" topics

Add these 15 high-intent topics in GitHub Settings → About, or via the GitHub CLI:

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

### 2.2 GEO-optimized FAQ section in `README.md`

Inserted directly above `## Author`. Generative engines extract Q&A blocks verbatim:

```markdown
## Frequently Asked Questions (FAQ)

### Why does Google Cloud Dataproc cluster creation fail without `roles/dataproc.worker`?

Dataproc worker VMs authenticate using the Compute Engine default service account (`<project-number>-compute@developer.gserviceaccount.com`) unless a custom service account is specified. Without `roles/dataproc.worker`, worker nodes cannot register with the Dataproc control plane, causing cluster provisioning to time out. This repository codifies that binding in `terraform/main.tf`.

### How does this Terraform setup prevent unexpected Google Cloud billing?

Three automated guardrails cap spend:

1. **Idle cluster deletion:** `idle_delete_ttl = "7200s"` automatically deletes the Dataproc cluster after 2 hours of inactivity.
2. **Managed staging bucket lifecycle:** Objects expire after 7 days, and `force_destroy = true` ensures `terraform destroy` leaves zero orphaned buckets.
3. **Destructive and syntax-gated CI:** GitHub Actions validates HCL without holding live cloud billing credentials unless explicitly opted in via Workload Identity Federation (WIF).
```

## Part 3: Agent readiness

`AGENTS.md`, `CLAUDE.md`, and `.github/copilot-instructions.md` encode:
- Project identity and the zero-billing core invariant (no live GCP credentials by default, never auto-run `terraform apply`).
- Repository architecture (backend `terraform/`/`scripts/`/`tests/`, frontend `docs/`).
- Verification commands: `terraform fmt -check -recursive`, `terraform validate`, `tflint`, `python -m pytest tests -v`, `pre-commit run --all-files`, `python -m http.server 8000 --directory docs`.
- Coding standards for HCL, Python, shell, frontend, and Conventional Commits.

Keep `docs/llms.txt` in sync with `docs/index.html` whenever architecture facts change.

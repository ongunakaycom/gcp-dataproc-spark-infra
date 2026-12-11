# Pull Request

## Summary

<!-- What does this change do, and why is it needed? -->

## Type of change

- [ ] Terraform configuration change
- [ ] CI/CD or tooling change
- [ ] Documentation update
- [ ] Other (please describe)

## IaC checklist

- [ ] `terraform fmt -check -recursive` passes (or `terraform fmt -recursive` was run)
- [ ] `terraform validate` passes
- [ ] `tflint` / `pre-commit run --all-files` passes
- [ ] `terraform plan` output has been reviewed, with special attention to destructive changes
- [ ] Any destructive changes (replace/destroy) are intentional and called out above
- [ ] Documentation (README, variable/output descriptions, examples) updated if inputs or outputs changed
- [ ] No secrets, real `.tfvars`, state files, or `.terraform/` artifacts are included

## Related issues

<!-- e.g. Closes #123 -->

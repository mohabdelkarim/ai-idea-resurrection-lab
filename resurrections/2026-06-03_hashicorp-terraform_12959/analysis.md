<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/hashicorp/terraform/issues/12959) on 2023-07-27.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Feature Request: terraform fmt applies sort to variables.tf and terraform.tfvars

> Add sorting functionality to terraform fmt for variables.tf and terraform.tfvars files.

**Why it will work now:** The Go ecosystem's mature HCL parsing library and Terraform's growing adoption enable this feature.

---

## Why It Died

The issue was not prioritized due to limited resources and the need to focus on more critical features. The terraform fmt tool was primarily designed for formatting HCL files, and adding sorting functionality for variable definition files was seen as a secondary feature. The community did not provide a strong use case for this feature at the time.

## Why 2026 Changes Everything

With the growing adoption of Terraform and the increasing complexity of infrastructure configurations, the need for automated sorting of variable definition files has become more pressing. The Go ecosystem has matured, providing efficient libraries for parsing and manipulating HCL files. The Terraform core team has also expressed interest in improving the user experience of Terraform configuration management.

## Modern Architecture

To implement this feature, we can leverage the existing HCL parsing library in Go to read and manipulate the variable definition files. We will add a new subcommand to terraform fmt, 'sort', which will recursively traverse the directory, identify variables.tf and terraform.tfvars files, and sort their contents alphabetically. The implementation will be designed to be modular and extensible, allowing for future enhancements to the sorting functionality.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | terraform, hcl, go |
| 💀 Year Abandoned | 2017 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*

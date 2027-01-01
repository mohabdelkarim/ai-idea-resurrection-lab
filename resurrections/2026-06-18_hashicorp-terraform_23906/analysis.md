<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/hashicorp/terraform/issues/23906) on 2024-06-14.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Request: Enable simple/native way to read .env files

> Implement a native way to read .env files in Terraform configurations.

**Why it will work now:** The dotenv library for Go and Terraform 1.x configuration improvements make .env file integration feasible now.

---

## Why It Died

The issue was not prioritized due to the existence of alternative solutions like terraform.tfvars and the lack of a clear, simple way to implement .env file reading directly into Terraform without adding significant complexity or security risks.

## Why 2026 Changes Everything

With the evolution of Terraform's ecosystem, particularly with Terraform 1.x and the introduction of more flexible configuration options, integrating .env file support directly into Terraform or providing a native, simple way to read .env files could now be more feasible. The use of HCL (HashiCorp Configuration Language) and potential improvements in Terraform's interpolation and configuration processing might offer a more straightforward implementation.

## Modern Architecture

To implement this feature, Terraform could introduce a new data source, similar to 'data.terraform_remote_state', but specifically for reading .env files. This data source could be configured with a path to the .env file and optionally, a list of variables to extract. Internally, Terraform would parse the .env file (using a library like dotenv for Go) and make the variables available for use in Terraform configurations. This approach maintains Terraform's configuration-as-code philosophy while enhancing usability.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 5/10 |
| ⏱️ Effort Estimate | ~40 hours |
| 🏷️ Tech Tags | terraform, configuration, env |
| 💀 Year Abandoned | 2020 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*

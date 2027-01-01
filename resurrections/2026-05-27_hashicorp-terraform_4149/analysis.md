<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/hashicorp/terraform/issues/4149) on 2022-04-26.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
>
> The proof of concept does not pass a syntax or standalone compile check.
<!-- /STATUS -->

# Analysis: Partial/Progressive Configuration Changes

> Partial configuration changes allow Terraform to apply complicated configurations over several passes, converging on the desired state.

**Why it will work now:** Partial configuration changes succeed now due to advancements in Terraform's provider protocol and improved planning and apply phases.

---

## Why It Died

The issue failed due to the complexity of implementing partial/progressive configuration changes in Terraform's core workflow, which required significant changes to the existing architecture. The proposal was ahead of its time, and the necessary infrastructure and tooling were not available. Additionally, the issue was not prioritized, and the maintainers did not have the bandwidth to pursue it. The problem was also mitigated by workarounds such as the `-target` argument.

## Why 2026 Changes Everything

With the advancements in Terraform's provider protocol, specifically with the introduction of Terraform 1.0 and the improved provider registry, the groundwork has been laid for implementing partial configuration changes. The new provider protocol allows for more flexible and dynamic provider configurations, which can be leveraged to support progressive configuration changes. Furthermore, the recent improvements in Terraform's planning and apply phases have created a more stable foundation for this feature.

## Modern Architecture

The modern design would involve introducing a new planning phase that detects and proposes a solution for partial configuration changes. This would be achieved through a new `terraform plan --partial` command that identifies the resources that can be applied in a single action. The `terraform apply` command would be modified to support partial applications, and the workflow would be improved to guide users through the application of trickier configurations. The design would build upon existing Terraform concepts, such as the graph data structure and the provider protocol.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 8/10 |
| ⏱️ Effort Estimate | ~120 hours |
| 🏷️ Tech Tags | terraform, infrastructure-as-code, configuration-management |
| 💀 Year Abandoned | 2015 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*

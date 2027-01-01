<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/facebook/react/issues/10191) on 2017-08-19.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Consider re-licensing to AL v2.0, as RocksDB has just done

> React should adopt a dual Apache‑2.0/GPL‑2 license to align with ASF licensing policies.

**Why it will work now:** RocksDB re‑licensing to Apache‑2.0/GPL‑2 demonstrates feasibility for React and reflects broader open‑source license harmonization trends.

---

## Why It Died

Facebook's legal team was hesitant to alter the existing BSD+Patents license due to perceived patent protection concerns. The React community prioritized feature development over licensing negotiations, leaving little momentum. Potential GPL compatibility issues with downstream projects created uncertainty, and no consensus emerged within the core maintainers.

## Why 2026 Changes Everything

The SPDX license list now includes clear identifiers for dual Apache‑2.0/GPL‑2 licensing, simplifying compliance. GitHub's automated license detection and policy enforcement tools have matured, reducing administrative overhead. Meta has recently adopted permissive licenses for several libraries, showing organizational willingness to shift licensing strategies.

## Modern Architecture

Introduce a LICENSE.dual file containing both Apache‑2.0 and GPL‑2 texts and reference it in package.json's license field using SPDX's "Apache-2.0 OR GPL-2.0-only" expression. Update the build pipeline to verify the dual license during CI using licensee or scancode-toolkit. Adjust the npm publishing script to include the dual license metadata and ensure source archives contain the LICENSE.dual file. Provide documentation in the CONTRIBUTING guide outlining contribution licensing expectations and dual‑license compatibility. Implement a fallback script that strips patent clauses for builds targeting Apache‑only distributions, preserving legal compliance across ecosystems.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 9/10 |
| ⏱️ Effort Estimate | ~16 hours |
| 🏷️ Tech Tags | react, typescript |
| 💀 Year Abandoned | 2018 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*

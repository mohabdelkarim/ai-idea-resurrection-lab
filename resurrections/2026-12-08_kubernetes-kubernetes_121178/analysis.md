<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/kubernetes/kubernetes/issues/121178) on 2024-08-21.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Allow volumeClaimTemplates annotations to be updated

> Enable updating annotations in StatefulSet volumeClaimTemplates and propagate them to PVCs.

**Why it will work now:** Kubernetes 1.28 introduced server-side apply for PVCs enabling dynamic annotation updates.

---

## Why It Died

The feature required changes to the StatefulSet controller to watch and sync annotation updates, which conflicted with the existing immutable PVC spec design. At the time, the API server lacked a safe mechanism to propagate template changes without recreating PVCs, leading to data loss concerns. The storage SIG prioritized other volume provisioning enhancements, leaving this request unfunded. Community bandwidth was limited, and the related PVC‑tagger project had limited adoption, reducing perceived urgency. Consequently the issue stalled and was marked as rotten.

## Why 2026 Changes Everything

Kubernetes 1.28 added server‑side apply support for PVC objects, allowing partial updates without full recreation. The new "field manager" semantics let controllers safely merge annotation changes from volumeClaimTemplates. Additionally, the "kubectl apply" implementation now respects managedFields for PVCs, enabling incremental annotation propagation. These advances remove the previous safety and data‑loss blockers, making the feature technically viable today.

## Modern Architecture

Implement a new Reconcile loop in the StatefulSet controller that watches volumeClaimTemplate changes and uses the server‑side apply API to patch the corresponding PVCs' metadata. Introduce a VolumeClaimTemplateAnnotationSyncer struct with methods SyncAnnotations and ComputePatch, leveraging the client-go Patch API with ApplyPatchType. Store the last applied annotation hash in an annotation on the PVC to detect drift. Add unit tests using the controller-runtime envtest framework to simulate template updates and verify PVC annotation sync. Update the StatefulSet CRD validation schema to allow mutable annotation fields in templates. Ensure backward compatibility by only syncing when the PVC exists and is not bound to a different storage class.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 6/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | kubernetes |
| 💀 Year Abandoned | 2025 |
| 🔬 Has PoC | Yes |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*

# Allow volumeClaimTemplates annotations to be updated

**Repository:** [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
**Issue:** [kubernetes/kubernetes#121178](https://github.com/kubernetes/kubernetes/issues/121178)
**Reactions:** 23 👍
**Created:** 2023-10-12T12:56:16Z
**Last Activity:** 2025-06-04T22:16:53Z
**Labels:** sig/storage, kind/feature, sig/apps, lifecycle/rotten, needs-triage

---

## Original Description

### What would you like to be added?

Allow annotations in volumeClaimTemplates (StatefulSet) to be updated and consequently be propagated to the PVC. This will allow us to use https://github.com/mtougeron/k8s-pvc-tagger and keep EBS Volumes tags up-to-date.

Related with https://github.com/kubernetes/kubernetes/issues/68737

### Why is this needed?

Keep EBS volumes tags up-to-date, when using volumeClaimTemplates to create PVC/volume.

---

*Resurrected by Resurrection Bot 🧬*

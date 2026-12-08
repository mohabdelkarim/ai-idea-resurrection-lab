# RFC: Allow volumeClaimTemplates annotations to be updated

Summary
The proposal adds support for updating annotations defined in a StatefulSet's volumeClaimTemplates and propagating those changes to the underlying PersistentVolumeClaims (PVCs). A new reconciliation path in the StatefulSet controller will detect annotation drift, compute a server‑side apply patch, and apply it to each PVC. The implementation leverages Kubernetes 1.28+ server‑side apply, managedFields, and a per‑PVC “annotation‑hash” marker to ensure safe, idempotent updates without recreating PVC objects.

Motivation
StatefulSets are the primary primitive for managing stateful workloads that require stable network identities and stable storage. VolumeClaimTemplates provide a convenient way to create one PVC per replica. However, the annotations field of a volumeClaimTemplate is currently immutable: any change to the template is ignored for existing PVCs, forcing users to delete and recreate PVCs to modify metadata such as backup policies, encryption flags, or custom monitoring labels. This creates operational friction, risk of data loss, and diverges from the general Kubernetes principle that metadata (labels/annotations) should be mutable. Since Kubernetes 1.28 introduced server‑side apply for PVCs, it is now possible to safely merge annotation changes without destroying the underlying volume. Enabling this feature will improve usability, reduce manual steps, and align StatefulSet behavior with other workload resources.

Detailed Design
1. Controller Changes
   - Introduce a new struct `VolumeClaimTemplateAnnotationSyncer` in `pkg/controller/statefulset`.
   - The syncer is invoked from the existing StatefulSet reconcile loop after the PVCs have been created.
   - For each volumeClaimTemplate, the syncer enumerates the PVCs belonging to the StatefulSet (by ownerReference and naming convention).
   - It reads the current PVC annotations and compares them to the template annotations. If they differ, it computes a patch using server‑side apply semantics:
        * Build a minimal `corev1.PersistentVolumeClaim` object containing only the `metadata.annotations` field populated with the desired set.
        * Add an annotation `statefulset.kubernetes.io/annotation-hash` on the PVC that stores a hash of the last applied annotation set.
        * Use the client-go `Patch` method with `types.ApplyPatchType` and the appropriate field manager name (e.g., "statefulset-controller").
   - The patch is applied; server‑side apply merges the new annotations while preserving other fields and respecting managedFields.
   - Errors are recorded and re‑queued with exponential backoff.
2. API Schema Updates
   - Update the StatefulSet OpenAPI v3 schema to mark `spec.volumeClaimTemplates[].metadata.annotations` as mutable (remove the `x-kubernetes-immutable` flag).
3. Annotation Drift Detection
   - The syncer stores the hash of the applied annotation set in `statefulset.kubernetes.io/annotation-hash` on each PVC.
   - On each reconcile, the controller recomputes the hash from the template and compares it to the stored value; a mismatch triggers a patch.
4. Tests
   - Add unit tests using `envtest` to simulate a StatefulSet with a volumeClaimTemplate, create PVCs, modify the template annotations, and verify that the PVCs receive the updated annotations without being recreated.
   - Add integration tests that exercise server‑side apply conflict handling when a user manually updates PVC annotations.
5. Compatibility & Safety
   - The controller only patches PVCs that are in `Bound` phase and have the same storage class as the template; PVCs that are pending or have diverged storage classes are left untouched.
   - Existing clusters that do not run the updated controller will continue to ignore annotation changes, preserving current behavior.

Drawbacks
- Additional controller logic introduces a small CPU and API‑server load overhead proportional to the number of PVCs per StatefulSet. In large clusters with thousands of PVCs, this could increase reconcile latency.
- Server‑side apply may surface conflicts if users manually edit PVC annotations with a different field manager. The controller will need to retry, potentially causing temporary reconciliation loops.
- Storing the hash annotation adds a tiny amount of metadata to each PVC, which could be considered noise for tools that enumerate annotations.

Alternatives
1. Manual Patch Workflow – Instruct users to run `kubectl patch pvc` after changing the template. This places the burden on operators and does not guarantee consistency across replicas.
2. Recreate PVCs – Delete and recreate PVCs via a rolling update of the StatefulSet. This is disruptive and risks data loss if the underlying storage does not support safe recreation.
3. Introduce a new CRD (e.g., PVCAnnotationSync) that users create to declaratively sync annotations. This adds another API surface and complexity compared to extending the existing StatefulSet controller.

Unresolved Questions
- How should the controller behave when a PVC is in `Lost` or `Failed` phase? The current design skips them, but a policy decision may be needed for edge‑case recovery.
- Should the controller support syncing other mutable fields (e.g., labels) in the future, and if so, how to version the implementation to avoid accidental breakage?
- What is the appropriate field manager name to avoid clashes with user‑managed apply operations? The proposal uses "statefulset-controller" but community feedback may suggest a more namespaced identifier.

---

*RFC generated by Resurrection Bot 🧬*

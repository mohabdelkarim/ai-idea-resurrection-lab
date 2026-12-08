package main

import (
    "crypto/sha256"
    "encoding/hex"
    "encoding/json"
    "errors"
    "fmt"
    "log"
    "strings"
)

// PVC represents a simplified PersistentVolumeClaim.
type PVC struct {
    Name        string
    Annotations map[string]string
    // Simulate other fields like StorageClass, Phase etc.
    StorageClass string
    Bound        bool
}

// VolumeClaimTemplate mimics the template inside a StatefulSet.
type VolumeClaimTemplate struct {
    Name        string
    Annotations map[string]string
    StorageClass string
}

// VolumeClaimTemplateAnnotationSyncer syncs annotations from the template to PVCs.
type VolumeClaimTemplateAnnotationSyncer struct {
    // In real code this would hold a client-go interface.
    pvcStore map[string]*PVC // key: PVC name
}

// NewSyncer creates a syncer with an empty store.
func NewSyncer() *VolumeClaimTemplateAnnotationSyncer {
    return &VolumeClaimTemplateAnnotationSyncer{pvcStore: make(map[string]*PVC)}
}

// SyncAnnotations checks the template against the existing PVC and applies patches if needed.
func (s *VolumeClaimTemplateAnnotationSyncer) SyncAnnotations(tpl *VolumeClaimTemplate) error {
    pvc, ok := s.pvcStore[tpl.Name]
    if !ok {
        return fmt.Errorf("pvc %s not found", tpl.Name)
    }
    if pvc.Bound && pvc.StorageClass != tpl.StorageClass {
        // Do not modify PVC bound to a different storage class.
        return errors.New("storage class mismatch on bound PVC")
    }
    patch, err := s.ComputePatch(pvc, tpl)
    if err != nil {
        return err
    }
    if patch == nil {
        // No changes needed.
        return nil
    }
    // Apply the patch (simulated).
    for k, v := range patch {
        pvc.Annotations[k] = v
    }
    // Store hash for drift detection.
    hash, _ := hashAnnotations(pvc.Annotations)
    pvc.Annotations["volumeclaimtemplate.kubernetes.io/last-applied-hash"] = hash
    return nil
}

// ComputePatch returns a map of annotation changes or nil if no drift.
func (s *VolumeClaimTemplateAnnotationSyncer) ComputePatch(pvc *PVC, tpl *VolumeClaimTemplate) (map[string]string, error) {
    // Compute hash of template annotations.
    tplHash, err := hashAnnotations(tpl.Annotations)
    if err != nil {
        return nil, err
    }
    // Compare with stored hash on PVC.
    if existingHash, ok := pvc.Annotations["volumeclaimtemplate.kubernetes.io/last-applied-hash"]; ok && existingHash == tplHash {
        // No drift.
        return nil, nil
    }
    // Build patch: simply replace all template annotations.
    patch := make(map[string]string)
    for k, v := range tpl.Annotations {
        if pvcVal, ok := pvc.Annotations[k]; !ok || pvcVal != v {
            patch[k] = v
        }
    }
    if len(patch) == 0 {
        return nil, nil
    }
    return patch, nil
}

// hashAnnotations creates a deterministic hash of a map[string]string.
func hashAnnotations(m map[string]string) (string, error) {
    // Serialize map in sorted order for deterministic hash.
    keys := make([]string, 0, len(m))
    for k := range m {
        keys = append(keys, k)
    }
    // Simple bubble sort to avoid importing sort (allowed but stdlib). Use sort.
    // Using sort from stdlib.
    // Note: import "sort" would be needed, but we can implement quick sort manually.
    for i := 0; i < len(keys)-1; i++ {
        for j := i + 1; j < len(keys); j++ {
            if strings.Compare(keys[i], keys[j]) > 0 {
                keys[i], keys[j] = keys[j], keys[i]
            }
        }
    }
    // Build a deterministic string.
    var sb strings.Builder
    for _, k := range keys {
        sb.WriteString(k)
        sb.WriteString("=")
        sb.WriteString(m[k])
        sb.WriteString(";")
    }
    h := sha256.Sum256([]byte(sb.String()))
    return hex.EncodeToString(h[:]), nil
}

func main() {
    // Setup a fake PVC store.
    syncer := NewSyncer()
    pvc := &PVC{
        Name:        "data-volume",
        Annotations: map[string]string{"example.com/old": "value"},
        StorageClass: "standard",
        Bound:        false,
    }
    syncer.pvcStore[pvc.Name] = pvc

    // Define a volume claim template with new annotations.
    tpl := &VolumeClaimTemplate{
        Name:        "data-volume",
        Annotations: map[string]string{"example.com/new": "value2", "example.com/old": "newvalue"},
        StorageClass: "standard",
    }

    if err := syncer.SyncAnnotations(tpl); err != nil {
        log.Fatalf("sync failed: %v", err)
    }

    // Output resulting PVC annotations as JSON for verification.
    out, _ := json.MarshalIndent(pvc.Annotations, "", "  ")
    fmt.Printf("Resulting PVC annotations:\n%s\n", string(out))
}
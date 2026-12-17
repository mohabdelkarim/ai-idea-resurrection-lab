package main

import (
    "encoding/json"
    "log"
    "net/http"
    "sort"
    "time"
)

// Alert represents a simplified alert structure.
type Alert struct {
    ID        string    `json:"id"`
    Active    bool      `json:"active"`
    Timestamp time.Time `json:"timestamp"`
}

// Sorter is a generic utility that sorts a slice based on a provided less function.
type Sorter[T any] struct {
    Less func(a, b T) bool
}

// Sort sorts the provided slice in‑place.
func (s Sorter[T]) Sort(data []T) {
    sort.Slice(data, func(i, j int) bool { return s.Less(data[i], data[j]) })
}

// activeFirstLess returns true if a should come before b: active alerts first,
// then by earliest timestamp.
func activeFirstLess(a, b Alert) bool {
    if a.Active != b.Active {
        return a.Active && !b.Active
    }
    return a.Timestamp.Before(b.Timestamp)
}

// alertsHandler returns a JSON list of alerts sorted with active ones on top.
func alertsHandler(w http.ResponseWriter, r *http.Request) {
    // In a real implementation alerts would be fetched from storage.
    sample := []Alert{{ID: "1", Active: false, Timestamp: time.Now().Add(-5 * time.Hour)},
        {ID: "2", Active: true, Timestamp: time.Now().Add(-2 * time.Hour)},
        {ID: "3", Active: false, Timestamp: time.Now().Add(-1 * time.Hour)},
        {ID: "4", Active: true, Timestamp: time.Now().Add(-3 * time.Hour)}}

    sorter := Sorter[Alert]{Less: activeFirstLess}
    sorter.Sort(sample)

    w.Header().Set("Content-Type", "application/json")
    enc := json.NewEncoder(w)
    if err := enc.Encode(sample); err != nil {
        http.Error(w, "failed to encode alerts", http.StatusInternalServerError)
        log.Printf("encoding error: %v", err)
        return
    }
}

func main() {
    http.HandleFunc("/api/v1/alerts", alertsHandler)
    srv := &http.Server{Addr: ":8080", ReadHeaderTimeout: 5 * time.Second}
    log.Println("starting server on :8080")
    if err := srv.ListenAndServe(); err != nil && err != http.ErrServerClosed {
        log.Fatalf("server error: %v", err)
    }
}
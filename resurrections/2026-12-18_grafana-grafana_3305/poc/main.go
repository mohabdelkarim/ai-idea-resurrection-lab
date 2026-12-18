package main

import (
    "context"
    "encoding/csv"
    "encoding/json"
    "errors"
    "fmt"
    "io"
    "log"
    "net/http"
    "strconv"
    "strings"
    "time"
)

// Config holds datasource settings supplied by Grafana UI.
type Config struct {
    URL       string `json:"url"`
    Delimiter string `json:"delimiter"` // "," or "\t"
    TimeCol   string `json:"timeCol"`   // column name or index
    ValueCol  string `json:"valueCol"`  // column name or index
    HasHeader bool   `json:"hasHeader"`
}

// DataSource implements a minimal Grafana backend.DataSource like interface.
type DataSource struct {
    httpClient *http.Client
}

// NewDataSource creates a datasource with a custom HTTP client.
func NewDataSource() *DataSource {
    return &DataSource{httpClient: &http.Client{Timeout: 30 * time.Second}}
}

// QueryData fetches the CSV/TSV file, parses it and returns JSON encoded time‑series.
func (ds *DataSource) QueryData(ctx context.Context, cfg Config) ([]byte, error) {
    if cfg.URL == "" {
        return nil, errors.New("url is required")
    }
    // Choose delimiter.
    delim := ','
    if cfg.Delimiter == "tab" || cfg.Delimiter == "\t" {
        delim = '\t'
    }

    // Build request with context for cancellation.
    req, err := http.NewRequestWithContext(ctx, http.MethodGet, cfg.URL, nil)
    if err != nil {
        return nil, fmt.Errorf("create request: %w", err)
    }
    resp, err := ds.httpClient.Do(req)
    if err != nil {
        return nil, fmt.Errorf("http get: %w", err)
    }
    defer resp.Body.Close()
    if resp.StatusCode != http.StatusOK {
        return nil, fmt.Errorf("unexpected status: %s", resp.Status)
    }

    // Parse CSV.
    reader := csv.NewReader(resp.Body)
    reader.Comma = delim
    reader.TrimLeadingSpace = true

    var records [][]string
    if cfg.HasHeader {
        // Read header to map column names.
        header, err := reader.Read()
        if err != nil {
            return nil, fmt.Errorf("read header: %w", err)
        }
        // Resolve column indexes.
        timeIdx := indexOf(header, cfg.TimeCol)
        valueIdx := indexOf(header, cfg.ValueCol)
        if timeIdx == -1 || valueIdx == -1 {
            return nil, errors.New("specified columns not found in header")
        }
        for {
            row, err := reader.Read()
            if err == io.EOF {
                break
            }
            if err != nil {
                return nil, fmt.Errorf("read row: %w", err)
            }
            records = append(records, []string{row[timeIdx], row[valueIdx]})
        }
    } else {
        // No header – treat TimeCol and ValueCol as zero‑based indexes.
        timeIdx, err := strconv.Atoi(cfg.TimeCol)
        if err != nil {
            return nil, fmt.Errorf("invalid timeCol index: %w", err)
        }
        valueIdx, err := strconv.Atoi(cfg.ValueCol)
        if err != nil {
            return nil, fmt.Errorf("invalid valueCol index: %w", err)
        }
        for {
            row, err := reader.Read()
            if err == io.EOF {
                break
            }
            if err != nil {
                return nil, fmt.Errorf("read row: %w", err)
            }
            if timeIdx >= len(row) || valueIdx >= len(row) {
                continue // skip malformed rows
            }
            records = append(records, []string{row[timeIdx], row[valueIdx]})
        }
    }

    // Transform to Grafana time‑series JSON format.
    type point struct {
        Time  int64   `json:"time"`
        Value float64 `json:"value"`
    }
    var series []point
    for _, r := range records {
        t, err := parseTime(r[0])
        if err != nil {
            log.Printf("skip row, bad time %s: %v", r[0], err)
            continue
        }
        v, err := strconv.ParseFloat(r[1], 64)
        if err != nil {
            log.Printf("skip row, bad value %s: %v", r[1], err)
            continue
        }
        series = append(series, point{Time: t.UnixNano() / int64(time.Millisecond), Value: v})
    }
    if len(series) == 0 {
        return nil, errors.New("no valid data points parsed")
    }
    return json.Marshal(series)
}

// indexOf returns the position of s in slice or -1.
func indexOf(slice []string, s string) int {
    for i, v := range slice {
        if strings.TrimSpace(v) == strings.TrimSpace(s) {
            return i
        }
    }
    return -1
}

// parseTime tries several common layouts.
func parseTime(v string) (time.Time, error) {
    layouts := []string{time.RFC3339, "2006-01-02 15:04:05", "2006-01-02"}
    v = strings.TrimSpace(v)
    for _, l := range layouts {
        if t, err := time.Parse(l, v); err == nil {
            return t, nil
        }
    }
    // Fallback: Unix timestamp in seconds.
    if sec, err := strconv.ParseInt(v, 10, 64); err == nil {
        return time.Unix(sec, 0), nil
    }
    return time.Time{}, fmt.Errorf("unrecognized time format: %s", v)
}

// main demonstrates a simple HTTP server exposing the datasource.
func main() {
    ds := NewDataSource()
    http.HandleFunc("/query", func(w http.ResponseWriter, r *http.Request) {
        // In a real plugin, cfg would be unmarshaled from Grafana's JSON payload.
        cfg := Config{
            URL:       r.URL.Query().Get("url"),
            Delimiter: r.URL.Query().Get("delim"),
            TimeCol:   r.URL.Query().Get("timeCol"),
            ValueCol:  r.URL.Query().Get("valueCol"),
            HasHeader: r.URL.Query().Get("header") == "true",
        }
        data, err := ds.QueryData(r.Context(), cfg)
        if err != nil {
            http.Error(w, err.Error(), http.StatusBadRequest)
            return
        }
        w.Header().Set("Content-Type", "application/json")
        w.Write(data)
    })
    log.Println("datasource listening on :8080")
    log.Fatal(http.ListenAndServe(":8080", nil))
}
package main

import (
    "errors"
    "fmt"
)

// Severity represents the alert severity level.
// It mirrors the proposed enum in the alerting core.
type Severity int

const (
    SeverityInfo Severity = iota // 0
    SeverityWarning               // 1
    SeverityCritical              // 2
)

func (s Severity) String() string {
    switch s {
    case SeverityInfo:
        return "Info"
    case SeverityWarning:
        return "Warning"
    case SeverityCritical:
        return "Critical"
    default:
        return "Unknown"
    }
}

// AlertCondition models a single condition within an alert rule.
// It may optionally override the rule's severity.
type AlertCondition struct {
    Name     string
    Threshold float64
    // OverrideSeverity, if non-nil, takes precedence over the rule's severity.
    OverrideSeverity *Severity
}

// AlertRule models an alert rule with a default severity and multiple conditions.
type AlertRule struct {
    ID        string
    Name      string
    // DefaultSeverity is used when a condition does not specify its own.
    DefaultSeverity Severity
    Conditions []AlertCondition
}

// evaluateCondition simulates condition evaluation and returns an error if the
// threshold is not met. In a real system this would involve metric queries.
func evaluateCondition(c AlertCondition, value float64) error {
    if value < c.Threshold {
        return errors.New("condition not met")
    }
    return nil
}

// DetermineSeverity decides which severity to use for a given condition.
func (r *AlertRule) DetermineSeverity(c AlertCondition) Severity {
    if c.OverrideSeverity != nil {
        return *c.OverrideSeverity
    }
    return r.DefaultSeverity
}

// Evaluate simulates the alert rule evaluation process.
func (r *AlertRule) Evaluate(metricValues map[string]float64) (bool, Severity, error) {
    for _, cond := range r.Conditions {
        val, ok := metricValues[cond.Name]
        if !ok {
            return false, SeverityInfo, fmt.Errorf("missing metric %s", cond.Name)
        }
        if err := evaluateCondition(cond, val); err != nil {
            // Condition not met; continue checking others.
            continue
        }
        // Condition met – fire alert with appropriate severity.
        sev := r.DetermineSeverity(cond)
        return true, sev, nil
    }
    // No condition triggered.
    return false, SeverityInfo, nil
}

func main() {
    // Create a rule with default severity Warning.
    rule := AlertRule{
        ID:   "rule-123",
        Name: "High CPU Usage",
        DefaultSeverity: SeverityWarning,
        Conditions: []AlertCondition{
            {
                Name:      "cpu_load",
                Threshold: 0.8,
                // No override – uses rule default (Warning).
            },
            {
                Name:      "disk_io",
                Threshold: 0.9,
                // Override to Critical for this specific condition.
                OverrideSeverity: func() *Severity { s := SeverityCritical; return &s }(),
            },
        },
    }

    // Simulated metric values.
    metrics := map[string]float64{
        "cpu_load": 0.85,
        "disk_io":  0.95,
    }

    fired, sev, err := rule.Evaluate(metrics)
    if err != nil {
        fmt.Printf("evaluation error: %v\n", err)
        return
    }
    if fired {
        fmt.Printf("Alert fired! Severity: %s\n", sev)
    } else {
        fmt.Println("No alert triggered.")
    }
}
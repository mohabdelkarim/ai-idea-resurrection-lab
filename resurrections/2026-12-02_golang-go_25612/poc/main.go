package main

import (
    "bufio"
    "errors"
    "flag"
    "fmt"
    "os"
    "regexp"
    "strings"
)

// ExportConfig holds a mapping from Go function name to desired export name.
type ExportConfig struct {
    FuncName   string
    ExportName string
}

// parseExportComments scans the provided file for lines of the form "//export Name"
// and returns a slice of ExportConfig. It returns an error if the file cannot be read.
func parseExportComments(filename string) ([]ExportConfig, error) {
    f, err := os.Open(filename)
    if err != nil {
        return nil, fmt.Errorf("failed to open file: %w", err)
    }
    defer f.Close()

    var configs []ExportConfig
    scanner := bufio.NewScanner(f)
    // regex matches "//export   Identifier"
    re := regexp.MustCompile(`^//export\s+(\w+)$`)
    lineNum := 0
    for scanner.Scan() {
        lineNum++
        line := strings.TrimSpace(scanner.Text())
        if matches := re.FindStringSubmatch(line); matches != nil {
            funcName := matches[1]
            // For this PoC we simply reuse the same name as export name.
            configs = append(configs, ExportConfig{FuncName: funcName, ExportName: funcName})
        }
    }
    if err := scanner.Err(); err != nil {
        return nil, fmt.Errorf("error reading file at line %d: %w", lineNum, err)
    }
    if len(configs) == 0 {
        return nil, errors.New("no //export directives found")
    }
    return configs, nil
}

// simulateWasmExport pretends to create a wasm export section from the configs.
// In a real compiler this would feed the linker; here we just print the mapping.
func simulateWasmExport(configs []ExportConfig) {
    fmt.Println("Simulated wasm export section:")
    for _, cfg := range configs {
        fmt.Printf(" - func -> \"%s\" (original: %s)\n", cfg.ExportName, cfg.FuncName)
    }
    // Also always export the default "run" entry for compatibility.
    fmt.Println(" - func -> \"run\" (runtime entry)")
}

func main() {
    // Simple CLI: go run this.go -file=my.go
    filePath := flag.String("file", "", "Path to Go source file to analyze")
    flag.Parse()

    if *filePath == "" {
        fmt.Fprintln(os.Stderr, "error: -file flag is required")
        os.Exit(1)
    }

    configs, err := parseExportComments(*filePath)
    if err != nil {
        fmt.Fprintf(os.Stderr, "failed to parse exports: %v\n", err)
        os.Exit(1)
    }

    simulateWasmExport(configs)
}
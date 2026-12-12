package main

import (
    "encoding/json"
    "errors"
    "fmt"
    "os"
    "strings"
)

// DockerRequest simulates a subset of the Docker Engine API request payload.
// In real code this would be part of the Docker client library.
type DockerRequest struct {
    Image          string `json:"Image"`
    Platform       string `json:"Platform,omitempty"`
    FallbackPlatform string `json:"FallbackPlatform,omitempty"`
}

// getEnvPlatform reads DOCKER_FALLBACK_PLATFORM from the environment.
func getEnvPlatform() (string, error) {
    val := os.Getenv("DOCKER_FALLBACK_PLATFORM")
    if val == "" {
        return "", errors.New("environment variable DOCKER_FALLBACK_PLATFORM not set")
    }
    // Basic validation – must contain a slash like "linux/amd64"
    if !strings.Contains(val, "/") {
        return "", fmt.Errorf("invalid platform format: %s", val)
    }
    return val, nil
}

// buildRequest creates a DockerRequest, injecting the fallback platform if provided.
func buildRequest(image string, primaryPlatform string) (*DockerRequest, error) {
    req := &DockerRequest{Image: image, Platform: primaryPlatform}
    fallback, err := getEnvPlatform()
    if err != nil {
        // No fallback defined – this is not fatal, just continue without it.
        fmt.Fprintf(os.Stderr, "warning: %v\n", err)
        return req, nil
    }
    req.FallbackPlatform = fallback
    return req, nil
}

// simulateAPICall pretends to send the request to the Docker daemon.
func simulateAPICall(req *DockerRequest) error {
    // Marshal to JSON for demonstration purposes.
    payload, err := json.MarshalIndent(req, "", "  ")
    if err != nil {
        return fmt.Errorf("failed to marshal request: %w", err)
    }
    fmt.Println("Sending request to Docker daemon:")
    fmt.Println(string(payload))
    // Here you would normally use the Docker client to send the request.
    // For the PoC we just return nil to indicate success.
    return nil
}

func main() {
    // Example usage – in real compose this would come from the service definition.
    image := "phpmyadmin/phpmyadmin:5"
    primaryPlatform := "linux/arm64"

    fmt.Printf("Preparing request for image %s on platform %s\n", image, primaryPlatform)
    req, err := buildRequest(image, primaryPlatform)
    if err != nil {
        fmt.Fprintf(os.Stderr, "error building request: %v\n", err)
        os.Exit(1)
    }

    if err := simulateAPICall(req); err != nil {
        fmt.Fprintf(os.Stderr, "error sending request: %v\n", err)
        os.Exit(1)
    }

    fmt.Println("Request completed successfully.")
}
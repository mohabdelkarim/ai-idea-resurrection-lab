# RFC: Memory usage spikes during WAL replay to more than normal usage

### Summary

This RFC proposes an optimization to reduce memory usage spikes during WAL (Write-Ahead Logging) replay on startup in Prometheus. The goal is to redesign the WAL segment loading process to utilize efficient data structures, algorithms, and concurrency features, minimizing memory footprint.




### Motivation

During WAL replay on startup, Prometheus experiences high memory usage, which can lead to performance issues and even crashes. The current implementation loads WAL segments into memory, causing a significant spike in memory usage. This issue is critical, especially for large datasets, as it affects the overall performance and reliability of Prometheus.




### Detailed Design

To address the high memory usage during WAL replay, we propose the following:

1. **Streaming Approach**: Implement a streaming approach to process WAL segments in chunks, rather than loading them entirely into memory. This can be achieved by utilizing a buffered reader to read segments in smaller chunks, reducing the memory footprint.

2. **Concurrency**: Leverage Go's built-in concurrency features to parallelize the loading of WAL segments. This can be done by utilizing goroutines to process multiple segments concurrently, reducing the overall memory usage.

3. **Caching Mechanism**: Implement a sophisticated caching mechanism to minimize memory usage. This can be achieved by utilizing a Least Recently Used (LRU) cache to store frequently accessed data, reducing the need to reload segments from disk.

4. **Efficient Data Structures**: Optimize data structures used during WAL replay to reduce memory allocation and garbage collection overhead. This can be achieved by utilizing more efficient data structures, such as buffers or queues, to store and process WAL segments.




### Drawbacks

The proposed solution has the following potential drawbacks:

1. **Increased Complexity**: The streaming approach and concurrency features may introduce additional complexity, requiring more testing and validation.

2. **Performance Overhead**: The caching mechanism and concurrency features may introduce performance overhead, potentially affecting the overall performance of Prometheus.




### Alternatives

Alternative solutions considered include:

1. **Loading WAL Segments in Batches**: Loading WAL segments in batches, rather than all at once, may reduce memory usage but may not address the root cause of the issue.

2. **Disabling WAL Replay**: Disabling WAL replay on startup may reduce memory usage but would compromise data integrity and durability.




### Unresolved Questions

The following questions remain unresolved:

1. **Optimal Chunk Size**: What is the optimal chunk size for the streaming approach to balance memory usage and performance?

2. **Concurrency Level**: What is the optimal concurrency level to balance performance and memory usage?

3. **Cache Size**: What is the optimal cache size to balance memory usage and performance?

These questions will be addressed through benchmarking, testing, and experimentation during the implementation phase.

---

*Drafted by an LLM.*

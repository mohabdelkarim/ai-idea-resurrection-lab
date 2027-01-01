# RFC: Service scale-to-zero (fka "Socket activation")

# Summary

This RFC proposes implementing socket activation, also known as scale-to-zero, in Kubernetes. The goal is to enable pods to scale down to zero replicas when not in use, reducing memory usage and improving resource efficiency. This feature is particularly useful for serverless computing, Knative, and other Kubernetes extensions.




# Motivation

The motivation behind this feature is to optimize resource utilization in Kubernetes clusters. Many applications, especially those built using serverless frameworks, experience periods of inactivity or low traffic. During these periods, the resources allocated to these applications are underutilized, leading to waste and increased costs. By scaling pods to zero when not in use, we can reduce memory usage and improve resource efficiency.




# Detailed Design

To implement socket activation, we propose the following:

* Introduce a new controller that integrates with the Horizontal Pod Autoscaler (HPA) to scale pods to zero when no requests are being processed.
* Use a custom metric to determine when to scale down to zero and when to scale back up.
* Modify the Kubernetes API to support scale-to-zero.
* Add a new webhook to handle the scaling logic.

The new controller will use the following components:

* HPA: to scale pods based on CPU utilization or other metrics.
* Cluster Autoscaler (CA): to scale the cluster up or down based on resource utilization.
* Custom metric: to determine when to scale down to zero and when to scale back up.

The implementation will involve the following steps:

1. Design and implement the new controller.
2. Integrate the controller with HPA and CA.
3. Modify the Kubernetes API to support scale-to-zero.
4. Implement the webhook to handle scaling logic.




# Drawbacks

The following are potential drawbacks of implementing socket activation:

* Increased complexity: adding a new controller and modifying the Kubernetes API may introduce additional complexity.
* Potential performance impact: scaling pods to zero and back up may introduce performance overhead.
* Limited applicability: socket activation may not be suitable for all types of applications.




# Alternatives

The following are alternative approaches to implementing socket activation:

* Using existing HPA and CA features to scale pods to zero.
* Implementing a custom scaling solution using Kubernetes APIs.

However, these alternatives have limitations. The existing HPA and CA features are not designed to scale pods to zero, and custom scaling solutions may be complex and difficult to maintain.




# Unresolved Questions

The following are unresolved questions related to implementing socket activation:

* How to determine when to scale down to zero and when to scale back up?
* What are the performance implications of scaling pods to zero and back up?
* How to handle pod scheduling and resource allocation when scaling to zero?

These questions will need to be addressed during the implementation phase of the feature.

---

*Drafted by an LLM.*

# RFC: capture output of provisioners into variables

# Summary

This RFC proposes a feature to capture the output of provisioners into Terraform variables for use in other resources. The goal is to enable users to leverage the results of provisioner executions in their Terraform configurations, enhancing the flexibility and power of Terraform.




# Motivation

Provisioners in Terraform are used to perform actions on resources after they are created. However, the output of these provisioners is not currently captured or exposed in a way that can be used by other parts of the Terraform configuration. This limitation makes it difficult to integrate provisioner outputs with other Terraform features, such as resource dependencies, data sources, and module outputs.




The motivation behind this feature is to unlock the potential of provisioners by making their output accessible. This would enable a wide range of use cases, such as:

* Using provisioner output to configure dependent resources
* Integrating provisioner output with data sources and module outputs
* Enhancing the automation and dynamic configuration capabilities of Terraform




# Detailed Design

The proposed implementation involves introducing a new data structure to store provisioner output, which would be accessible through a built-in data source. The design consists of the following components:

*   **Provisioner Output Data Structure**: A new data structure would be introduced to store the output of provisioners. This data structure would be similar to the existing `locals` and `variables` data structures.
*   **Provisioner Runtime Modifications**: The provisioner runtime would be modified to capture the output of provisioners and store it in the new data structure.
*   **Terraform State Modifications**: The Terraform state would be modified to store the provisioner output data structure.
*   **provisioner_output Data Source**: A new `provisioner_output` data source would be introduced to make the provisioner output accessible to other parts of the Terraform configuration.




The implementation would involve the following steps:

1.  Define the provisioner output data structure and its schema.
2.  Modify the provisioner runtime to capture output and store it in the new data structure.
3.  Update the Terraform state to store the provisioner output data structure.
4.  Implement the `provisioner_output` data source.




# Drawbacks

The proposed implementation has the following drawbacks:

*   **Security Risks**: Capturing provisioner output could introduce security risks if not implemented properly. For example, if a provisioner outputs sensitive data, it could be stored in the Terraform state and potentially exposed.
*   **Complexity**: The implementation would add complexity to the Terraform core, which could make it harder to maintain and debug.




# Alternatives

The following alternatives were considered:

*   **Using External Tools**: One alternative is to use external tools, such as shell scripts or programming languages, to capture the output of provisioners and make it available to Terraform. However, this approach would require additional infrastructure and could add complexity to the overall system.
*   **Modifying Provisioner Behavior**: Another alternative is to modify the behavior of provisioners to output data in a format that can be easily consumed by Terraform. However, this approach would require changes to the provisioner implementation and could break existing workflows.




# Unresolved Questions

The following questions remain unresolved:

*   **Handling Sensitive Data**: How would sensitive data output by provisioners be handled? Would it be encrypted and stored securely, or would it be stored in plain text?
*   **Data Validation**: How would the provisioner output data be validated to ensure it conforms to the expected schema?
*   **Error Handling**: How would errors be handled if a provisioner fails to output data in the expected format?

---

*Drafted by an LLM.*

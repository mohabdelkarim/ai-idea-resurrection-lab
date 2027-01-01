# RFC: Partial/Progressive Configuration Changes

## Summary

This RFC proposes the implementation of partial/progressive configuration changes in Terraform. The goal is to allow users to apply complicated configurations over several passes, converging on the desired state. This feature will improve the user experience when working with complex configurations and reduce the complexity of managing infrastructure as code.

## Motivation

Currently, Terraform requires a complete and accurate configuration to apply changes. However, in real-world scenarios, configurations can be complex and may need to be applied in a progressive manner. The existing `-target` argument provides a workaround, but it has limitations and can lead to inconsistencies. With the advancements in Terraform's provider protocol and recent improvements in the planning and apply phases, the groundwork has been laid for implementing partial configuration changes.

## Detailed Design

The proposed design involves introducing a new planning phase that detects and proposes a solution for partial configuration changes. This will be achieved through a new `terraform plan --partial` command that identifies the resources that can be applied in a single action. The `terraform apply` command will be modified to support partial applications, and the workflow will be improved to guide users through the application of trickier configurations.

The implementation will build upon existing Terraform concepts, such as the graph data structure and the provider protocol. The new planning phase will analyze the configuration and identify the resources that can be applied independently. The `terraform plan --partial` command will provide a detailed report of the resources that can be applied in a single action, along with any dependencies or conflicts.

## Drawbacks

One of the main drawbacks of this proposal is the added complexity to the Terraform workflow. The new planning phase and modified `terraform apply` command may require additional infrastructure and tooling to support partial configuration changes. Additionally, there may be edge cases where partial configuration changes lead to inconsistencies or conflicts.

However, the benefits of this feature, including improved user experience and reduced complexity, outweigh the drawbacks. The implementation will include robust testing and validation to ensure that partial configuration changes are handled correctly and consistently.

## Alternatives

One alternative to this proposal is to continue using the `-target` argument as a workaround. However, this approach has limitations and can lead to inconsistencies. Another alternative is to require users to manage complex configurations manually, which can be time-consuming and error-prone.

The proposed solution provides a more elegant and scalable approach to managing complex configurations and improves the overall user experience.

## Unresolved Questions

* How will partial configuration changes interact with Terraform's existing locking and concurrency mechanisms?
* How will users be guided through the application of trickier configurations, and what additional tooling or infrastructure will be required?
* What are the implications of partial configuration changes on Terraform's state management and data consistency?

These questions will be addressed during the implementation phase, and the solution will be refined based on feedback from users and maintainers.

---

*Drafted by an LLM.*

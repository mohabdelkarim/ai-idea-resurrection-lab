# RFC: feat: better RAG

### Summary

This RFC proposes the generalization of the Documents tab in Open-WebUI to support multiple data sources, including folders, APIs, and databases. The goal is to create a modular and extensible architecture for Data Sources, enabling users to easily integrate various data sources and enhancing the overall functionality of the platform.




### Motivation

The current Documents tab is limited to document-based data sources. However, users and developers have expressed interest in integrating other types of data sources, such as APIs and databases. The proposed feature will enable users to:

* Integrate data from multiple sources, providing a unified view of information
* Leverage existing data sources, reducing duplication of effort
* Enhance the platform's functionality and appeal to a broader range of users

The increasing adoption of Open-WebUI and advancements in modern web development frameworks make this feature more feasible and valuable.




### Detailed Design

The proposed design involves creating a modular and extensible architecture for Data Sources. This will include:

* A base class or interface for Data Sources, defining common properties and methods
* Concrete implementations for different types of sources, such as:
	+ Document: existing document-based data source
	+ Folder: data source for folders and file systems
	+ API connector: data source for APIs, utilizing libraries like Axios or Fetch API
	+ Database connector: data source for databases, leveraging libraries like TypeORM
* A plugin-based architecture to facilitate easy addition of new Data Sources

The API connectors will utilize existing libraries like Axios or the Fetch API to interact with APIs. Database connectors will leverage TypeORM or similar libraries to interact with databases.




### Drawbacks

The proposed feature may introduce additional complexity, requiring significant development effort and testing. Potential drawbacks include:

* Increased maintenance burden due to the added complexity
* Potential performance impact due to the integration of multiple data sources
* Security risks associated with integrating external data sources




### Alternatives

Alternative approaches include:

* Implementing a data virtualization layer, abstracting data access and reducing the need for multiple data sources
* Utilizing existing data integration tools and services, such as ETL (Extract, Transform, Load) tools
* Prioritizing specific data sources, such as APIs or databases, and implementing them separately

However, the proposed approach provides a more comprehensive and extensible solution, enabling users to integrate various data sources and enhancing the platform's functionality.




### Unresolved Questions

The following questions remain to be addressed:

* How will the plugin-based architecture be implemented, and what are the requirements for developing and deploying plugins?
* What are the performance and scalability implications of integrating multiple data sources, and how will they be addressed?
* How will security and authentication be handled for external data sources, and what are the requirements for authorization and access control?

---

*Drafted by an LLM.*

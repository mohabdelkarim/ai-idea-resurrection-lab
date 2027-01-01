# RFC: Index signature is missing in type (only on interfaces, not on type alias)

Summary

--------

This RFC proposes to enhance the TypeScript type system by allowing index signatures on interfaces. This change aims to improve type compatibility between interfaces and type aliases, making interfaces more versatile and aligned with type aliases.


Motivation

-----------

Currently, TypeScript allows index signatures on type aliases but not on interfaces. This inconsistency limits the usability of interfaces in scenarios where type aliases are more flexible. For example, when defining a type that represents a collection of properties, interfaces are more commonly used due to their extendability and implementability. However, the lack of index signatures on interfaces forces developers to choose type aliases, which might not offer the same level of abstraction or tooling support.


The primary motivation is to reconcile the behavior between interfaces and type aliases regarding index signatures. This enhancement would make interfaces more competitive and flexible, allowing developers to use them in a broader range of scenarios without sacrificing type safety.


Detailed Design

----------------

### Overview

The proposal involves updating the TypeScript type checker to support index signatures on interfaces. This includes:

1. **Syntax Support**: Allowing the syntax for index signatures within interfaces.

2. **Type Checking**: Updating type checking logic to handle index signatures on interfaces properly.

3. **Inference**: Enhancing type inference to automatically consider index signatures when checking compatibility between interfaces and type aliases.


### Syntax Support

Interfaces will support index signatures similar to type aliases. For example:

typescript
interface MyInterface {

  [key: string]: any;

  foo: string;

}




### Type Checking

The type checker will need to ensure that any property members of an interface are compatible with its index signature. For instance:

typescript
interface MyInterface {

  [key: string]: string;

  foo: string;

}

// OK

interface MyInterface2 {

  [key: string]: string;

  foo: number;

}

// Error: Type 'number' is not assignable to type 'string'.
```


### Inference

The type system will infer index signatures for interfaces when their properties align with the index signature type. This means that interfaces with string index signatures could be inferred from their properties:

typescript
interface MyInterface {

  foo: string;

  bar: string;

}

// Inferred index signature: [key: string]: string;




Drawbacks

----------

1. **Complexity**: Adding index signatures to interfaces could introduce additional complexity in the type checker, potentially affecting performance.

2. **Type Safety**: There is a risk of weakening type safety if index signatures are not properly restricted or if they interact poorly with existing type features.

3. **Backwards Compatibility**: Changes to the type system might require updates to existing codebases to adapt to new features or to avoid errors.


Alternatives

------------

1. **Retain Current Behavior**: Maintain the status quo, where interfaces do not support index signatures. This approach avoids potential complexity and safety issues but does not address the inconsistency between interfaces and type aliases.

2. **Introduce a New Type Form**: Instead of modifying interfaces, introduce a new type form that combines the benefits of interfaces and type aliases. This could offer more flexibility but might confuse users due to the additional complexity.


Unresolved Questions

--------------------

1. **Interaction with Mapped Types**: How will index signatures on interfaces interact with mapped types? Ensuring compatibility and coherent behavior is crucial.

2. **Impact on Performance**: What performance implications will this change have, especially for large codebases? Optimization strategies might be necessary.

3. **User Adoption**: How will users adapt to this change? Clear documentation and migration guides will be essential for a smooth transition.

---

*Drafted by an LLM.*

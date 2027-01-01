# RFC: Suggestion: Regex-validated string type

## 1. Summary

This RFC proposes the introduction of a regex-validated string type in TypeScript, allowing developers to enforce string patterns at compile-time. The proposed type, `RegexString<TRegex extends string>`, would leverage template literal types and a type-level regex API to validate strings against a provided regex pattern.

## 2. Motivation

Currently, TypeScript's type system does not provide a built-in way to enforce string patterns at compile-time. This limitation can lead to runtime errors or the need for additional validation logic. A regex-validated string type would enable developers to catch errors early and improve code maintainability.

## 3. Detailed Design

The proposed `RegexString<TRegex extends string>` type would take a regex pattern as a type parameter and ensure that any string value assigned to a variable of this type conforms to the provided pattern. The type would utilize template literal types and type-level string manipulation to achieve this.

For example:
typescript
type Email = RegexString<`^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`>;

// Valid assignments
const email1: Email = 'user@example.com';
const email2: Email = 'another.user@example.co.uk';

// Invalid assignments
const email3: Email = 'invalid-email'; // Type error
const email4: Email = 123; // Type error
The `RegexString` type would be designed to work seamlessly with existing TypeScript features, such as type inference, union types, and intersection types.

## 4. Drawbacks

1. **Performance impact**: The type-level regex validation may introduce a performance overhead during type checking, potentially affecting the overall development experience.
2. **Complexity**: The implementation of the `RegexString` type would require significant changes to the TypeScript type system, which could lead to increased complexity and potential maintenance challenges.
3. **Regex pattern limitations**: The type would only support a subset of regex features, as not all regex patterns can be safely evaluated at type level.

## 5. Alternatives

1. **Runtime validation**: Developers could use existing libraries or implement custom runtime validation logic to achieve similar results. However, this approach would not provide the same level of compile-time safety.
2. **Branded types**: TypeScript's branded types (e.g., `OpaqueString`) could be used to create a similar effect, but they would not provide the same level of pattern enforcement.

## 6. Unresolved Questions

1. **Regex pattern syntax**: How would the regex pattern be specified and parsed at type level? Would it be limited to a specific subset of regex features?
2. **Error messages**: How would type errors be reported and displayed to the developer? Would custom error messages be supported?
3. **Interoperability**: How would the `RegexString` type interact with existing TypeScript types and features, such as conditional types and mapped types?

---

*Drafted by an LLM.*

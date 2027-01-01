# RFC: proposal: sync, sync/atomic: add PoolOf, MapOf, ValueOf

## 1. Summary

This RFC proposes the addition of type-safe PoolOf, MapOf, and ValueOf to the sync and atomic packages in the Go standard library, leveraging Go generics for compile-time type safety.

## 2. Motivation

The current sync.Pool, sync.Map, and atomic.Value types in Go provide low-level, type-unsafe mechanisms for managing temporary objects, concurrent maps, and atomic values, respectively. While they are powerful, their lack of type safety can lead to runtime errors and makes the code harder to maintain.

With the introduction of Go generics in Go 1.18, it is now technically feasible to create type-safe variants of these types. This proposal aims to enhance the standard library by providing PoolOf, MapOf, and ValueOf types that ensure type safety at compile time.

## 3. Detailed Design

The proposal involves adding the following types to the sync and atomic packages:

- `sync.PoolOf[T any]`: A type-safe pool for temporary objects of type T. It would provide methods similar to sync.Pool but with generic type safety.
- `sync.MapOf[K comparable, V any]`: A type-safe map for concurrent access, where K is the key type and V is the value type. It would offer methods akin to sync.Map but with the added benefit of compile-time type checking.
- `atomic.ValueOf[T any]`: A type-safe wrapper for atomic.Value, allowing for atomic load and store operations on values of type T.

Example API:

go
package sync

type PoolOf[T any] struct{ /* ... */ }

func (p *PoolOf[T]) Get() *T { /* ... */ }
func (p *PoolOf[T]) Put(x *T) { /* ... */ }

package sync

type MapOf[K comparable, V any] struct{ /* ... */ }

func (m *MapOf[K, V]) Load(key K) (V, bool) { /* ... */ }
func (m *MapOf[K, V]) Store(key K, value V) { /* ... */ }

package atomic

type ValueOf[T any] struct{ /* ... */ }

func (v *ValueOf[T]) Load() T { /* ... */ }
func (v *ValueOf[T]) Store(val T) { /* ... */ }
## 4. Drawbacks

1. **API Surface Increase**: Adding these types will increase the API surface of the sync and atomic packages. This could make the standard library more comprehensive but also more daunting for new users.
2. **Potential for Overlap**: There might be overlap in functionality with existing packages or third-party libraries that offer similar generic synchronization utilities.

## 5. Alternatives

1. **Third-Party Libraries**: Instead of adding to the standard library, users could rely on third-party libraries that provide similar functionality. However, having these types in the standard library ensures consistency and reliability.
2. **Custom Implementations**: Users could create their own type-safe versions using Go generics. However, custom implementations might not be as optimized or thoroughly tested as standard library offerings.

## 6. Unresolved Questions

1. **Performance Implications**: How will the performance of these generic types compare to their type-unsafe counterparts?
2. **Naming Conventions**: Are the proposed names (PoolOf, MapOf, ValueOf) consistent with Go's naming conventions and intuitive for users?
3. **Documentation and Examples**: How will documentation and examples be provided to help users understand the benefits and usage of these new types?

---

*Drafted by an LLM.*

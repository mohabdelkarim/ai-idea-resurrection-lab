import { promises as fs } from "fs";

/**
 * A value that can be awaited – either a direct value or a PromiseLike.
 */
export type Awaitable<T> = T | PromiseLike<T>;

/**
 * Executes a callback that may return a value synchronously or asynchronously.
 * The result is always returned as a Promise.
 */
export async function runCallback<T>(cb: () => Awaitable<T>): Promise<T> {
  try {
    const result = await cb();
    return result;
  } catch (err) {
    console.error("runCallback error:", err);
    throw err;
  }
}

/**
 * Demonstrates usage of runCallback with synchronous, asynchronous, and real async I/O.
 */
export async function demo(): Promise<void> {
  // Synchronous callback
  const sync = await runCallback(() => 123);
  console.log("sync result:", sync);

  // Asynchronous callback returning a Promise
  const asyncRes = await runCallback(() => Promise.resolve(456));
  console.log("async result:", asyncRes);

  // Real async work – reading this source file
  const fileSnippet = await runCallback(async () => {
    const data = await fs.readFile(__filename, "utf8");
    return data.slice(0, 30);
  });
  console.log("file snippet:", fileSnippet);
}

/**
 * Mimics Promise.then but accepts an Awaitable as the initial value and the callback.
 */
export function thenLike<T, U>(value: Awaitable<T>, fn: (arg: T) => Awaitable<U>): Promise<U> {
  return Promise.resolve(value).then(arg => fn(arg));
}

/**
 * Utility that maps over an Awaitable, preserving the Awaitable nature of the result.
 */
export async function mapAwaitable<T, U>(input: Awaitable<T>, mapper: (v: T) => Awaitable<U>): Promise<U> {
  try {
    const val = await input;
    return await mapper(val);
  } catch (e) {
    console.error("mapAwaitable error:", e);
    throw e;
  }
}

/**
 * Tests for thenLike with both sync and async callbacks.
 */
export async function testThenLike(): Promise<void> {
  const resSync = await thenLike(10, x => x * 2);
  console.log("thenLike sync:", resSync);

  const resAsync = await thenLike(Promise.resolve(20), async x => {
    return x + 5;
  });
  console.log("thenLike async:", resAsync);
}

// Execute demos with top‑level error handling
(async () => {
  try {
    await demo();
    await testThenLike();
    // Demonstrate mapAwaitable
    const mapped = await mapAwaitable("hello", s => s.toUpperCase());
    console.log("mapped result:", mapped);
  } catch (e) {
    console.error("Unexpected error in demo execution:", e);
  }
})();

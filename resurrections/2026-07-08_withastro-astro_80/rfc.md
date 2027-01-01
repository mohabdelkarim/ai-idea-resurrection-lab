# RFC: 💡 RFC: SSR

# Summary

This RFC proposes the addition of experimental support for server-side rendering (SSR) with dynamic routes in Astro. The goal is to provide a flexible and efficient way to render dynamic pages on the server, while maintaining Astro's existing static site generation capabilities.




# Motivation

Astro's initial focus on launching as a static site builder led to the omission of server-side rendering (SSR) support. However, with the maturity of modern web development frameworks and growing demand for dynamic SSR, it's now feasible to reconsider this feature. The introduction of new tools and technologies, such as improved TypeScript support and enhanced Node.js performance, makes SSR more feasible. The success of similar features in other frameworks like Next.js and SvelteKit provides a clear path forward.




# Detailed Design

To implement SSR in Astro, we propose introducing a new adapter system, similar to SvelteKit, which allows for easy deployment to various platforms including Node.js and Cloudflare Workers. Dynamic pages can utilize file-based routing, borrowing concepts from Next.js. The implementation should include a mechanism for registering dynamic props, potentially through a `getServerSideProps` method. This feature can be initially released behind an experimental flag to ensure a smooth integration with Astro's existing static site generation capabilities.

The adapter system will provide a layer of abstraction between Astro and the deployment platform, allowing for easy integration with different environments. The file-based routing system will enable developers to create dynamic pages using a familiar and intuitive API. The `getServerSideProps` method will allow developers to fetch data on the server and pass it to the page component.




# Drawbacks

One potential drawback of adding SSR support is the increased complexity of the Astro codebase. This may lead to longer maintenance and development times. Additionally, SSR can introduce new performance considerations, such as handling server-side rendering of dynamic pages and managing cache invalidation.

Another potential drawback is the potential for conflicts with Astro's existing static site generation capabilities. To mitigate this, the SSR feature can be initially released behind an experimental flag, allowing developers to opt-in to the new feature and providing a clear path for migration.




# Alternatives

One alternative to implementing SSR in Astro is to rely on existing solutions, such as using a separate SSR framework or library. However, this approach may lead to a fragmented developer experience and increased complexity for users.

Another alternative is to prioritize other features or improvements, such as enhancing Astro's static site generation capabilities or improving performance. However, with the growing demand for dynamic SSR and the maturity of modern web development frameworks, we believe that adding SSR support is a key opportunity for Astro to stay competitive and provide a more comprehensive solution for developers.




# Unresolved Questions

* How will the `getServerSideProps` method be implemented and integrated with Astro's existing API?
* What are the performance implications of SSR in Astro, and how will we mitigate potential performance regressions?
* How will we handle cache invalidation and server-side rendering of dynamic pages?
* What are the deployment and operational considerations for SSR in Astro, and how will we ensure a smooth experience for developers?

These questions will need to be addressed as part of the implementation and testing of the SSR feature in Astro.

---

*Drafted by an LLM.*

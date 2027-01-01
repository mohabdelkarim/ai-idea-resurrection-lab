# RFC: feat: Improvments to Collections RAG

1. Summary
Add user‑specific collection management to Open WebUI, enabling each authenticated user (or group) to create, read, update, and delete their own Retrieval‑Augmented Generation (RAG) document sets. The proposal introduces a CollectionService, extends the Prisma schema with multi‑tenant fields, secures API routes with NextAuth.js middleware, and provides a new CollectionsManager UI component. This delivers fine‑grained access control, isolates data per tenant, and aligns the project with modern tooling (LangChain 0.2, Prisma 5, NextAuth.js 5).

2. Motivation
Open WebUI currently stores RAG documents in a single global collection, which means any user can query or modify any document. This limits adoption in multi‑user environments such as teams, classrooms, or SaaS deployments. The lack of role‑based access control also creates security concerns and hampers compliance with data‑privacy regulations. With the recent release of LangChain’s multi‑tenant utilities, Prisma’s native tenant patterns, and NextAuth.js 5’s role‑based session handling, the technical barriers that previously prevented per‑user collections have been removed. Implementing this feature will:
- Enable personal knowledge bases for each user.
- Allow group‑level sharing with explicit permissions.
- Reduce accidental data leakage.
- Increase the product’s appeal to enterprise customers.

3. Detailed Design
**Backend**
- Extend `schema.prisma`:
  ```prisma
  model Collection {
    id        String   @id @default(uuid())
    name      String
    ownerId   String   @index
    groupId   String?  @index
    createdAt DateTime @default(now())
    updatedAt DateTime @updatedAt
    documents Document[]
    @@unique([ownerId, name])
  }
  ```
  The `ownerId` references the `User.id` table; `groupId` references an optional `Group.id` table for shared collections.
- Implement `src/services/CollectionService.ts` with methods `create(userId, data)`, `list(userId, filter?)`, `get(userId, collectionId)`, `update(userId, collectionId, data)`, `delete(userId, collectionId)`. Each method validates ownership or group membership before performing Prisma queries.
- Update the RAG pipeline (`src/rag/pipeline.ts`) to accept a `collectionId` parameter. The pipeline fetches documents via `prisma.document.findMany({ where: { collectionId } })` ensuring isolation.
- Secure API routes (`pages/api/collections/*.ts`) with NextAuth.js middleware:
  ```ts
  import { getSession } from "next-auth/react";
  const session = await getSession({ req });
  if (!session) return res.status(401).end();
  // authorize based on ownerId or group membership
  ```
  Unauthorized attempts return 403.

**Frontend**
- Add `components/CollectionsManager.tsx` using React hooks and TypeScript. It displays a list of the user’s collections, allows creation/editing via a modal, and supports group sharing toggles.
- Integrate with existing global state (e.g., Redux or Zustand) to store the selected collection ID, which the RAG chat component will read to pass to the backend.
- Update the chat input component to include a dropdown of available collections.

**Testing**
- Unit tests for `CollectionService` using Jest with mocked Prisma client.
- Integration tests for API routes using `supertest` and NextAuth.js mock sessions.
- UI tests with React Testing Library to verify permission‑based rendering and CRUD flows.

4. Drawbacks
- Increased code complexity and larger surface area for security bugs; rigorous testing is required.
- Additional database tables may affect performance for very large deployments; indexing strategies must be monitored.
- Users without a collection will experience a slight UI change (empty state) which may require UX polish.

5. Alternatives
- **Single shared collection with tags**: Simpler but does not provide true isolation; still vulnerable to accidental data exposure.
- **External storage per user (e.g., S3 buckets)**: Provides strong isolation but adds operational overhead and cost, and complicates the RAG pipeline.
- **Feature flag to enable per‑user collections later**: Could delay value delivery; the proposed design is incremental and can be toggled via config.

6. Unresolved Questions
- How should group membership be managed? Should we introduce a full `Group` model now or defer to a later iteration?
- What quota limits (documents per collection, storage size) are appropriate to prevent abuse?
- Will existing global collections be migrated automatically to a default user-owned collection, and how will that migration be handled without downtime?
- Are there any compliance requirements (e.g., GDPR “right to be forgotten”) that necessitate additional data‑deletion APIs?

---

*Drafted by an LLM.*

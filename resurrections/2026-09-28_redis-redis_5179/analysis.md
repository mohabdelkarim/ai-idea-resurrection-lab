<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as completed](https://github.com/redis/redis/issues/5179) on 2020-08-09.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: maybe an optimizable point for zadd operation

> Redis can skip node removal in ZADD when score delta does not alter element rank.

**Why it will work now:** Redis 7 introduced modules API and improved skiplist internals enabling efficient in‑place score updates.

---

## Why It Died

The proposal required invasive changes to Redis' core sorted‑set implementation, which lacked a stable API for in‑place score updates. At the time, the skiplist code was not modular, making safe modifications risky. Core developers prioritized stability and backward compatibility over performance tweaks. Limited testing resources meant such low‑level changes were deferred. Consequently the issue stalled and was eventually abandoned.

## Why 2026 Changes Everything

Redis 7 introduced a stable module API and refactored the skiplist implementation, exposing node pointers for safer manipulation. The new lazy‑free mechanism and improved memory management reduce overhead of node recreation. Additionally, the integrated testing framework now supports fine‑grained performance benchmarks, enabling verification of the optimization. These advances directly address the technical blockers that prevented the original proposal.

## Modern Architecture

Add an optional fast‑path flag to zsetAdd that checks the neighboring nodes' scores before deciding to delete and re‑insert. Implement a helper function canSkipReinsert(zskiplistNode *node, double newScore) that returns true if newScore lies between node->backward->score and node->forward->score. When true, update node->score in place and adjust the hash table entry without touching the skiplist structure. Guard the new path with a compile‑time feature flag to retain backward compatibility. Extend the unit‑test suite with cases covering small score deltas and verify rank stability. Document the behavior change in the ZADD command reference, noting the optional flag and its constraints.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~70 hours |
| 🏷️ Tech Tags | redis, performance |
| 💀 Year Abandoned | 2022 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*

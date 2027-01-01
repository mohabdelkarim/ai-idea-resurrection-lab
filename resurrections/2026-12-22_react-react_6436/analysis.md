# Support Passive Event Listeners

> The original passive‑event request stalled, but React 17 already treats some events as passive by default.

**Why it still matters:** Adding a general passive option remains relevant to give developers fine‑grained control over event behavior.

[Original issue](https://github.com/react/react/issues/6436) in `react/react`

---

## Why it stalled

The last activity was in August 2020 where gaearon said the discussion would continue in a new issue (19651). No further comments on the original thread indicate a decision, so the request stalled without resolution.

## Where it stands today

React 17 changed event delegation to attach listeners to roots instead of the document, and the team decided to treat touchstart, touchmove, and wheel listeners as passive by default. This addresses part of the original concern but does not provide a general passive‑by‑default API.

## How it could be built

Implement support for passive options by allowing the on<Event> prop to accept either a function or an object with handler, passive, and capture fields, as proposed in earlier comments. The event plugin would detect an object value, extract the handler and options, and register the listener with addEventListener using those options. For backward compatibility, plain functions continue to be treated as before. Integration with the React 17 root‑level delegation ensures the passive flag is respected for events like touchstart, touchmove, and wheel. Documentation would be added to describe the new prop shape and its interaction with preventDefault. Tests would verify that passive listeners do not allow preventDefault and that active listeners still work when passive is false.

## Evidence

Each quote below was checked against the linked source when this page was generated.

- A developer reported a Chrome warning about wheel events that could be fixed with passive listeners.
  > I just hit a warning in chrome about handling the wheel event, which could be optimized if it were registered as a passive event handler.
  >
  > [Comment by radubrehar (none, 2016-08-18)](https://github.com/react/react/issues/6436#issuecomment-240663065)

- A proposal suggested using an object with passive and capture fields in JSX.
  > &lt;SomePassiveElement onScroll={{ passive: true, capture: true, handler: this.onScrollThatJustListens, }} />
  >
  > [Comment by romulof (none, 2016-09-30)](https://github.com/react/react/issues/6436#issuecomment-250686972)

- Another comment showed a similar JSX object syntax proposal.
  > return &lt;div onScroll={{ handler: this.handleScroll, passive: true }} />;
  >
  > [Comment by romulof (none, 2016-10-17)](https://github.com/react/react/issues/6436#issuecomment-254331351)

- Concern was raised about how React 17's event delegation affects passive listeners.
  > I wonder about the implications of the change of the event delegation from React v17.
  >
  > [Comment by oliviertassinari (contributor, 2020-08-19)](https://github.com/react/react/issues/6436#issuecomment-676135176)

- The team decided to treat touchstart, touchmove, and wheel listeners as passive by default in React 17.
  > we're going to emulate Chrome's behavior and treat these as passive by default when attaching to roots.
  >
  > [Issue #19651 linked from the thread](https://github.com/react/react/issues/19651#issuecomment-676477249)

---

| Metric | Value |
|--------|-------|
| Historical interest | 8/10 (280 reactions, 62 comments, 251,581 stars) |
| Effort estimate | ~40 hours (model estimate: Implementing object‑syntax handling, updating the event plugin, adding tests and documentation drives the effort) |
| Tags | javascript, react, testing |
| Last activity | 2020-08-19 |
| Checked PoC | No |
| RFC | No |

*Written by an LLM from the sources above and published by Resurrection Bot. It can still be wrong, so check before acting on it.*

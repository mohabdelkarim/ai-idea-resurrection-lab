# Support Passive Event Listeners

> React still documents no passive option on event props, although it now offers ref listeners.

**Why it still matters:** Passivity decides whether a handler can stop scrolling, and event props give no way to choose it.

[Original issue](https://github.com/react/react/issues/6436) in `react/react`

---

## Why it stalled

In August 2020 the React 17 side of the question moved to issue #19651. That discussion settled the default for touch and wheel events, and gaearon wrote that it did not solve the usability issue. The original thread has had no comment since 19 August 2020.

## Where it stands today

React 17 kept onTouchStart, onTouchMove and onWheel passive. React 19.3.0 released Fragment Refs, whose addEventListener takes the same options as the DOM method, so a listener can be added to the wrapped elements without an extra wrapper node. That gives a route for some cases in the thread. The React DOM docs for event props still describe handler functions and mention no passive option.

## How it could be built

Start from what already works: a ref with a native listener, or a Fragment ref on React 19.3 or later. An option on event props, such as the object form proposed in the thread, is a harder change. React attaches its listeners at the root, and passivity belongs to the native listener, so a choice made on one element cannot simply be read when the event arrives. A proposal would need to say whether such handlers get their own listener on the element, and how they order and stop propagation next to delegated handlers.

## First experiment

In a small scrollable element on React 19.3, call preventDefault from onWheel, from a ref listener with passive set to false, and from a Fragment ref listener with the same option. Record which of the three stops scrolling, the order they fire in, and the browser and React versions.

## Evidence

Each quote below was checked against the linked source when this page was generated.

- A developer hit a Chrome warning that a passive wheel handler would address.
  > I just hit a warning in chrome about handling the wheel event, which could be optimized if it were registered as a passive event handler.
  >
  > [Comment by radubrehar (none, 2016-08-18)](https://github.com/react/react/issues/6436#issuecomment-240663065)

- In 2016 sebmarkbage wrote that React still wanted the option, with the design open.
  > We still want to support this as an option but the problem space is still incomplete
  >
  > [Comment by sebmarkbage (contributor, 2016-09-29)](https://github.com/react/react/issues/6436#issuecomment-250580879)

- One proposal passes an object with passive and capture fields instead of a function.
  > onScroll={{ passive: true, capture: true, handler: this.onScrollThatJustListens, }}
  >
  > [Comment by romulof (none, 2016-09-30)](https://github.com/react/react/issues/6436#issuecomment-250686972)

- React 17 kept touch and wheel handlers passive.
  > Keep `onTouchStart`, `onTouchMove`, and `onWheel` passive.
  >
  > [React 17.0.0 changelog](https://github.com/react/react/blob/main/CHANGELOG.md#1700-october-20-2020)

- The React 17 decision left the usability problem open.
  > This doesn't solve the usability issue but that's orthogonal to the 17 release
  >
  > [Comment by gaearon on #19651 (collaborator, 2020-08-19)](https://github.com/react/react/issues/19651#issuecomment-676477249)

- React 19.3.0 released Fragment Refs.
  > Fragment Refs: Add Refs to `&lt;Fragment />` to support composable platform behavior
  >
  > [React 19.3.0 changelog](https://github.com/react/react/blob/main/CHANGELOG.md#1930-september-9-2026)

- A Fragment ref can add a listener to the elements it wraps.
  > Adds an event listener to all first-level DOM children of the Fragment.
  >
  > [React docs: Fragment, addEventListener](https://react.dev/reference/react/Fragment#addeventlistener)

---

| Metric | Value |
|--------|-------|
| Historical interest | 8/10 (280 reactions, 62 comments, 251,581 stars) |
| Effort estimate | ~40 hours (estimate: An option on event props touches the DOM event system, types, tests and docs) |
| Tags | javascript, react, testing |
| Last activity | 2020-08-19 |
| Checked PoC | No |
| RFC | No |

*Based on the sources above. It can still be wrong, so check before acting on it.*

# Support Passive Event Listeners

**Repository:** [react/react](https://github.com/react/react)
**Issue:** [react/react#6436](https://github.com/react/react/issues/6436)
**Reactions:** 280 👍
**Created:** 2016-04-07T18:42:47Z
**Last Activity:** 2020-08-19T14:35:25Z
**Labels:** Type: Feature Request, Component: DOM, Type: Big Picture, React Core Team

---

## Original Description

https://github.com/WICG/EventListenerOptions/blob/gh-pages/explainer.md

It would be good to have everything be passive by default and only opt-in to active when needed. E.g. you could listen to text input events but only preventDefault or used controlled behavior when you have active listeners.

Similarly, we could unify this with React Native's threading model. E.g. one thing we could do there is synchronously block the UI thread when there are active listeners such as handling keystrokes.

cc @vjeux @ide


---

*Resurrected by Resurrection Bot*

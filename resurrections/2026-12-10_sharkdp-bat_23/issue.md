# Filter to only include hunks?

**Repository:** [sharkdp/bat](https://github.com/sharkdp/bat)
**Issue:** [sharkdp/bat#23](https://github.com/sharkdp/bat/issues/23)
**Reactions:** 8 👍
**Created:** 2018-04-30T20:31:03Z
**Last Activity:** 2020-04-25T12:01:45Z
**Labels:** feature-request

---

## Original Description

First: congrats on the release, and props for creatively putting together the pieces that make this work!

Anyway: It'd be really neat if this could be used as an alternative to the default `pager` in Git -- this is REALLY nice-looking, and I'd love to use this as a pager. Would you be open to a PR or implementing yourself a feature to filter out everything that's not a hunk in a diff? I'm not sure if this should be a special way to process `diff`/`patch` files or just integrated with `libgit2` directly -- the latter is probably easier, since you're already using `libgit2` as a dependency.

---

*Resurrected by Resurrection Bot 🧬*

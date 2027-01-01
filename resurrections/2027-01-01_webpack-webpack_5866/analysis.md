# Webpack without bundling for server-side compilation

> Webpack still has no documented option that emits compiled files one by one without bundling.

**Why it still matters:** Server code that finds files by path, such as database migrations, breaks when everything is bundled.

[Original issue](https://github.com/webpack/webpack/issues/5866) in `webpack/webpack`

---

## Why it stalled

A webpack member called it a great feature in 2020 and said in 2021 that it was on the roadmap, to be built after limitations in ES module output were fixed. A few weeks later the member also named caching work that a fast bundleless mode would need. No member has commented on the thread since August 2021.

## Where it stands today

A search of the option schema and recent release notes of webpack 5.114.5 found no option for this. Third-party plugins exist, but the transpile-webpack-plugin repository is archived and webpack-emit-all-plugin has not been pushed to since 2020.

## How it could be built

Treat each module reached from the entry as its own output file, keeping its path relative to the project root, and run loaders as usual. The hard parts are rewriting imports so they resolve between emitted files, keeping source maps correct, and deciding how externals and node_modules are handled. Before designing this, ask the maintainers whether the ES module output work they named has removed the blocker.

## First experiment

On the current webpack release, build two source files that import each other with module output enabled and one entry per file. Record whether shared modules are duplicated or rewritten into runtime chunks, and whether the emitted files import each other by their own paths.

## Evidence

Each quote below was checked against the linked source when this page was generated.

- The request is to compile files and keep the directory structure, without bundling.
  > only compile files and then output them back out while preserving the directory structure, essentially skipping the bundling step.
  >
  > [Original issue by amirmohsen (none)](https://github.com/webpack/webpack/issues/5866)

- In 2020 a webpack member welcomed the feature.
  > Yes, it will be great feature, we will consider it after the stable webpack 5 release
  >
  > [Comment by alexander-akait (member, 2020-08-28)](https://github.com/webpack/webpack/issues/5866#issuecomment-682473958)

- In 2021 the same member tied it to finishing ES module output.
  > after fixing limitations we will implement this
  >
  > [Comment by alexander-akait (member, 2021-07-01)](https://github.com/webpack/webpack/issues/5866#issuecomment-872135210)

- Weeks later the member also named caching work needed for a fast bundleless mode.
  > we will implement `ETag` and other caches, it requires for fast bundless mode
  >
  > [Comment by alexander-akait (member, 2021-08-20)](https://github.com/webpack/webpack/issues/5866#issuecomment-902828679)

- One user's migration tool cannot find files once they are bundled into one.
  > Since webpack bundles the whole thing as one file, the tool cannot find these files on disk.
  >
  > [Comment by moltar (none, 2020-06-16)](https://github.com/webpack/webpack/issues/5866#issuecomment-644686075)

- A third-party plugin implements the behaviour outside webpack.
  > transpiles input files into output files individually without bundling together.
  >
  > [transpile-webpack-plugin README (repository archived)](https://github.com/licg9999/transpile-webpack-plugin#readme)

---

| Metric | Value |
|--------|-------|
| Historical interest | 6/10 (90 reactions, 32 comments, 66,020 stars) |
| Effort estimate | ~24 hours (estimate: Import rewriting, source maps, a new output option, tests and docs drive the effort) |
| Tags | javascript, node |
| Last activity | 2024-03-22 |
| Checked PoC | No |
| RFC | No |

*Based on the sources above. It can still be wrong, so check before acting on it.*

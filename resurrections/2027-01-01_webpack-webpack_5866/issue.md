# Webpack without bundling for server-side compilation

**Repository:** [webpack/webpack](https://github.com/webpack/webpack)
**Issue:** [webpack/webpack#5866](https://github.com/webpack/webpack/issues/5866)
**Reactions:** 90 👍
**Created:** 2017-10-21T22:19:45Z
**Last Activity:** 2024-03-22T13:05:28Z
**Labels:** 

---

## Original Description

**Do you want to request a *feature* or report a *bug*?**
Feature

**What is the current behavior?**
Webpack always bundles files and this is not a desirable behaviour when compiling server-side code. I know that it sounds like an oxymoron to ask for it not to bundle since webpack is a "bundler".

**What is the expected behavior?**
It would be great if webpack could accept an option to only compile files and then output them back out while preserving the directory structure, essentially skipping the bundling step.

**If this is a feature request, what is motivation or use case for changing the behavior?**
When writing a universal react application, the entire react app is shared between client and server. Moreover, may other files such as schemas, validation logic, utils, api clients, etc are also shared and need to be compiled separately for the browser and node.js. Currently, I have two webpack config files, one for client and one for server. This generates two bundled files.

While this setup works fine for now, it does negatively impact my development speed. Node.js code is really not meant to be bundled. For instance, after bundling, you can't use `fs.read` with a relative path anymore. The biggest issue, however, which has led me on a path to find an alternative is the terrible debugging experience. With recent versions of Node, we can use [Chrome Dev Tools](https://nodejs.org/dist/latest-v8.x/docs/api/debugger.html) to debug our server application. Unfortunately, due to limitations of the dev tools, we don't have acccess to source maps when debugging the server code. Believe it or not, this is a huge nightmare when trying to debug server code and all you have is one massive webpack-generated file. There's an [open issue](https://github.com/nodejs/node/issues/8369) about this problem on node.js' github repo but so far, there doesn't seem to be any fix.

I can use something like gulp-babel to compile my server code but that won't handle assets like webpack does so it won't work for react ssr. Moreover, gulp doesn't "crawl" the import statements like webpack does so I have to completely separate my server and client code into separate folders (or use a silly naming convention like ".server.js") which again causes many issues when it comes to shared files. Probably more than 50% of my application is shared files so you can imagine what a nightmare that would be trying to separate client and server.

If webpack had an option to disable the bundling step and just output files after compilation, then this problem would be resolved.

---

*Copied from the GitHub issue.*

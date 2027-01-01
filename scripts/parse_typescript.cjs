// Parse a standalone sketch without importing it or resolving dependencies.
const fs = require("node:fs");
const [, , library, file] = process.argv;
const ts = require(library);
const source = ts.createSourceFile(file, fs.readFileSync(file, "utf8"), ts.ScriptTarget.Latest);
for (const diagnostic of source.parseDiagnostics) {
  console.error(ts.flattenDiagnosticMessageText(diagnostic.messageText, "\n"));
  process.exitCode = 1;
}

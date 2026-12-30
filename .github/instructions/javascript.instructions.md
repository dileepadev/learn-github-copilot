---
applyTo: "examples/javascript/**/*.js"
---

# JavaScript

- Support Node.js 22 and later. Do not add npm packages.
- Use CommonJS modules, 2 spaces for indentation, `const` or `let`, and semicolons.
- Give every exported function a JSDoc comment with its parameters and return value.
- Add each function to `module.exports` and to the demo at the bottom of the file.
- Write tests with `node:test` and `node:assert/strict`, in files named `*.test.js`. Use mock timers instead of waiting.
- When keys come from data, group with a `Map` or `Object.create(null)`, not with `{}`.

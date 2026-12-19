# ES Modules: `export` and `import`

Splitting a program into **modules** keeps each file focused and avoids polluting global scope. Standard **ES Modules** use `export` and `import`:
- **Named exports:** `export function formatFee(n) { ... }` imported with exact braces `import { formatFee } from "./fees.js";`.
- **Default export:** `export default function createClinic() { ... }` imported without braces `import createClinic from "./clinic.js";`.
- **CommonJS (Node legacy / scripts):** `module.exports = { ... }` and `const { ... } = require("./fees.js");` — which our Node test harnesses also support seamlessly!

<!-- page -->

## Complete Worked Example

```js
// fees.js (ES module syntax)
export function formatFee(dollars) {
  return `$${dollars.toFixed(2)}`;
}
export const TAX_RATE = 0.05;

// main.js
// import { formatFee, TAX_RATE } from "./fees.js";
console.log(formatFee(25 * (1 + TAX_RATE)));
```

**Console output:**
```text
$26.25
```

<!-- page -->

## Module Import Traps

**Watch out:**
- **Omitting `.js` in browser ES module paths or confusing named vs default imports:**
```js
// BROKEN in browsers: missing .js extension -> 404 Not Found!
// import { formatFee } from "./fees";
// BROKEN: curly braces on a default export (or omitting braces on a named export)
// import formatFee from "./fees.js"; // SyntaxError if formatFee is a named export!
```

## Key Points
- Named exports (`export function foo`) require matching curly braces (`import { foo } from "./file.js"`).
- Every ES module runs in strict mode automatically with its own private top-level scope.

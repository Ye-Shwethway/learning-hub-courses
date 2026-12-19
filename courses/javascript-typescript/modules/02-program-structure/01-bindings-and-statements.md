# Bindings (`const`, `let`, `var`) and Statements

In modern JavaScript, declare variables (bindings) with **`const`** by default, and use **`let`** only when you genuinely need to reassign the variable later. Both `const` and `let` are **block-scoped** (visible only inside their enclosing `{ ... }`).

Avoid legacy **`var`**! `var` ignores block scope (`if`/`for`) and is **hoisted** to the top of its function initialized to `undefined`.

<!-- page -->

## Complete Worked Example

```js
const clinicName = "Greenwood Clinic";
let patientsWaiting = 3;
patientsWaiting += 2;
console.log(`${clinicName}: ${patientsWaiting} waiting`);
```

**Console output:**
```text
Greenwood Clinic: 5 waiting
```

<!-- page -->

## Hoisting Surprises with `var`

**Watch out:**
- **Hoisting lets `var` silently read `undefined` before its declaration:**
```js
console.log(oldCount);   // undefined  <-- NO error! var was hoisted!
var oldCount = 10;

// With let/const, reading before declaration throws ReferenceError immediately:
// console.log(newCount); // ReferenceError: Cannot access 'newCount' before initialization
let newCount = 10;
```
Also note: `const` prevents *reassigning* the binding (`x = 2` throws `TypeError`), though an object or array held by `const` can still have its contents mutated.

## Key Points
- Default to `const`; switch to `let` only when reassignment is needed.
- Never use `var` — its function scoping and hoisting hide bugs as silent `undefined`.

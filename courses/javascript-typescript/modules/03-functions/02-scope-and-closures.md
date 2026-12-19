# Lexical Scope and Closures

Every `{ ... }` block creates a **lexical scope**: inner code can read bindings from outer scopes, while outer code cannot see bindings declared inside an inner block.

A **closure** happens when an inner function remembers and continues to access bindings from its enclosing function **even after the outer function has already returned**! Closures let you build private counters and customized helper factories cleanly.

<!-- page -->

## Complete Worked Example

```js
function makeCounter(start = 0) {
  let count = start;
  return function next() {
    count += 1;
    return count;
  };
}

const ticketNum = makeCounter(100);
console.log(ticketNum());
console.log(ticketNum());
console.log(ticketNum());
```

**Console output:**
```text
101
102
103
```

Each call to `makeCounter()` creates its own independent private `count` that outside code cannot accidentally overwrite.

<!-- page -->

## Closure Loop Trap

**Watch out:**
- **Sharing a `var` loop variable across closures:**
```js
const fns = [];
for (var i = 0; i < 3; i++) {
  fns.push(() => i);
}
console.log(fns[0](), fns[1](), fns[2]()); // 3 3 3  <-- all share ONE var i!
// Using `let i = 0` gives each iteration its own fresh binding -> 0 1 2!
```

## Key Points
- Inner functions capture outer lexical bindings as a **closure**.
- Closures keep private state alive without global variables.
- Always use `let` (not `var`) in loops that create closures.

# Arrays, Copying vs Mutation, and Core Methods

JavaScript arrays (`const items = ["Bandages", "Gloves"]`) are zero-indexed, dynamically sized lists with `.length`, `.push(x)` (append), `.pop()` (remove last), `.includes(x)`, `.slice(start, end)` (non-mutating copy), and spread syntax **`[...arr, extra]`** (non-mutating copy + append).

<!-- page -->

## Complete Worked Example

```js
const original = [10, 20, 30];
const copy = [...original, 40];
console.log("original:", original);
console.log("copy:", copy);
console.log("slice(1,3):", copy.slice(1, 3));
```

**Console output:**
```text
original: [ 10, 20, 30 ]
copy: [ 10, 20, 30, 40 ]
slice(1,3): [ 20, 30 ]
```

<!-- page -->

## Mutation vs Copying Traps

**Watch out:**
- **Assigning an array copies the *reference*, NOT the elements:**
```js
const a = [1, 2];
const b = a;       // BOTH point to the same array!
b.push(99);
console.log(a);    // [ 1, 2, 99 ]  <-- a was mutated too!
// Use [...a] to create an independent shallow copy!
```
- **`.sort()` sorts numbers *alphabetically* by default!** `[10, 2, 1].sort()` returns `[1, 10, 2]`! Always pass a numeric comparator: `[...nums].sort((a, b) => a - b)`.

## Key Points
- Use `[...arr]` or `.slice()` to copy an array before mutating it.
- Always pass `(a, b) => a - b` to `.sort()` for numeric sorting.

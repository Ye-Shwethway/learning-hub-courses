# Conditionals, Truthiness, and Nullish Coalescing

JavaScript branches with `if (...) { ... } else if (...) { ... } else { ... }`, `switch`, and the ternary operator `cond ? a : b`.

Every value has a **truthiness** in `if (val)`. Exactly **six** values are **falsy** (everything else — including `[]` and `{}` — is truthy!):
`false`, `0`, `""`, `null`, `undefined`, and `NaN`.

For defaults, prefer **nullish coalescing (`??`)** over `||`: `a ?? b` falls back to `b` **only** when `a` is `null` or `undefined` — preserving valid `0` and `""`!

<!-- page -->

## Complete Worked Example

```js
function triageLevel(tempC) {
  if (tempC >= 39.0) return "High";
  if (tempC >= 37.5) return "Moderate";
  return "Normal";
}

console.log(triageLevel(39.4));
console.log(triageLevel(37.8));
console.log(triageLevel(36.7));
```

**Console output:**
```text
High
Moderate
Normal
```

<!-- page -->

## The `||` vs `??` Zero-Default Trap

**Watch out:**
- **Using `||` for numeric defaults clobbers `0`:**
```js
const stock = 0;
console.log(stock || 10);  // 10  <-- BUG! 0 is falsy so || overwrote it!
console.log(stock ?? 10);  // 0   <-- RIGHT! ?? only replaces null/undefined
```
Always use `??` when `0`, `false`, or `""` is a legitimate value.

## Key Points
- Only 6 values are falsy: `false`, `0`, `""`, `null`, `undefined`, `NaN`.
- Use `??` (nullish coalescing) instead of `||` for defaults whenever `0` or `""` is valid.

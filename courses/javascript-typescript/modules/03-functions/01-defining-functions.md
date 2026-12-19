# Defining Functions, Defaults, and Rest Parameters

Functions package reusable logic. JavaScript supports **default parameters** (`function greet(name = "Guest")`) and **rest parameters** (`function sum(...nums)`), which collect any extra arguments into a real array.

If a function reaches its closing `}` without executing `return`, it returns **`undefined`**.

<!-- page -->

## Complete Worked Example

```js
function applyDiscount(price, pct = 10) {
  return price * (1 - pct / 100);
}

function sumAll(...nums) {
  let total = 0;
  for (const n of nums) total += n;
  return total;
}

console.log(applyDiscount(100));
console.log(applyDiscount(100, 25));
console.log(sumAll(3, 5, 7));
```

**Console output:**
```text
90
75
15
```

<!-- page -->

## Missing `return` Trap

**Watch out:**
- **Forgetting `return` inside a function body:**
```js
function double(n) {
  n * 2;   // BROKEN: computed and thrown away!
}
console.log(double(5));  // undefined
```
Always write `return n * 2;` explicitly in `{ ... }` function bodies.

## Key Points
- Default parameters (`pct = 10`) kick in when an argument is omitted or `undefined`.
- Rest parameters (`...nums`) gather variable arguments into an array.
- Omitting `return` makes a function return `undefined`.

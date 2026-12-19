# Loops: `while`, `for`, and `for...of`

JavaScript gives you three everyday loops:
- **`for (let i = 0; i < n; i++)`** — classic counted loop.
- **`for (const item of list)`** — iterates directly over **values** in an array or string (cleanest choice!).
- **`while (cond)`** — repeats while a condition stays true; use `break` to exit early and `continue` to skip to the next iteration.

<!-- page -->

## Complete Worked Example

```js
let sum = 0;
for (let i = 1; i <= 5; i++) {
  sum += i;
}
console.log("Sum 1..5:", sum);

for (const dept of ["First Aid", "Lab"]) {
  console.log("Dept:", dept);
}
```

**Console output:**
```text
Sum 1..5: 15
Dept: First Aid
Dept: Lab
```

<!-- page -->

## `for...in` vs `for...of` Trap

**Watch out:**
- **Using `for...in` on an array instead of `for...of`:**
```js
const prices = [10, 20, 30];
for (const x in prices) {
  console.log(x);  // "0", "1", "2" (string INDICES, not values!)
}
for (const x of prices) {
  console.log(x);  // 10, 20, 30 (actual values!)
}
```
Always use **`for...of`** for array values!

## Key Points
- Use `for (const x of arr)` to loop over array values cleanly.
- Use `for (let i = 0; i < n; i++)` when you need a numeric index.
- Avoid `for...in` on arrays — it iterates string property keys, not elements.

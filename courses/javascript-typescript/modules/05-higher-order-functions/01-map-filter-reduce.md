# Transforming Arrays with `map`, `filter`, and `reduce`

A **higher-order function** accepts another function as an argument. Three non-mutating array methods replace most manual `for` loops:
- **`.map(fn)`** — transforms every element 1-to-1 into a new array of the **same length**.
- **`.filter(pred)`** — keeps only elements where `pred(x)` is truthy, returning a new (usually shorter) array.
- **`.reduce(fn, initialValue)`** — folds the whole array down to a **single value** (sum, max, object).

<!-- page -->

## Complete Worked Example

```js
const prices = [4, 15, 8, 25];
const discounted = prices.map((p) => p * 0.9);
const expensive = prices.filter((p) => p >= 10);
const total = prices.reduce((acc, p) => acc + p, 0);

console.log(discounted);
console.log(expensive);
console.log(total);
```

**Console output:**
```text
[ 3.6, 13.5, 7.2, 22.5 ]
[ 15, 25 ]
52
```

<!-- page -->

## The Missing Initial-Value `reduce` Trap

**Watch out:**
- **Omitting `initialValue` in `.reduce()` crashes on an empty array:**
```js
[].reduce((acc, n) => acc + n, 0);  // 0 (safe!)
// [].reduce((acc, n) => acc + n);  // TypeError: Reduce of empty array with no initial value!
```
Always pass the second argument (`0`, `[]`, `{}`) to `.reduce()`.

## Key Points
- `.map` transforms elements 1-to-1; `.filter` keeps matching elements; `.reduce` folds to one value.
- All three return new values without mutating the original array.
- Always provide an explicit `initialValue` to `.reduce()`.

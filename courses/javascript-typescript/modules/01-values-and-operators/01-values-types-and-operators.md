# Values, Types, and Operators

JavaScript runs inside browsers and on servers via **Node.js**. Unlike Python or Dart, JavaScript has a single **`number`** type for both integers and decimals (64-bit IEEE-754 floats), alongside **`string`**, **`boolean`** (`true`/`false`), **`undefined`** (missing/unassigned), and **`null`** (intentionally empty).

Arithmetic operators (`+`, `-`, `*`, `/`, `%`, `**`) and logical operators (`&&`, `||`, `!`) work just like Dart. Use **`typeof value`** to inspect a value's runtime type, and **`console.log(...)`** to print output.

<!-- page -->

## Complete Worked Example

```js
console.log(typeof 42);
console.log(typeof 3.14);
console.log(typeof "clinic");
console.log(typeof true);
console.log(10 % 3, 2 ** 4);
```

**Console output:**
```text
number
number
string
boolean
1 16
```

Notice both `42` and `3.14` report `number`, and `10 % 3` gives remainder `1` while `2 ** 4` gives `16`.

<!-- page -->

## Classic JavaScript Value Traps

**Watch out:**
- **`typeof null` returns `"object"`** (a famous 1995 bug kept for web compatibility):
```js
console.log(typeof null);     // "object"  <-- NOT "null"!
console.log(null === null);   // true      <-- always test with === null
```
- **Floating-point `0.1 + 0.2`:**
```js
console.log(0.1 + 0.2);           // 0.30000000000000004
console.log(0.1 + 0.2 === 0.3);   // false!
console.log(Math.abs((0.1 + 0.2) - 0.3) < 1e-9); // true
```
Never compare non-integer floats with `===`; use integer cents or a small tolerance `1e-9`.

## Key Points
- JavaScript's core primitives are `number`, `string`, `boolean`, `undefined`, and `null`.
- Always check for `null` with `val === null` (never `typeof val === "null"`).
- Compare floating-point calculations with a tolerance (`Math.abs(a - b) < 1e-9`) or integer cents.

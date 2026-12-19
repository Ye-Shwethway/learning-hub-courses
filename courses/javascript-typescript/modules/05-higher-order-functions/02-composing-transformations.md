# Composing Pipelines, `find`, `some`, and `every`

Because `.filter()` and `.map()` both return fresh arrays, you can **chain** them into readable left-to-right data pipelines. Three more higher-order methods answer everyday questions cleanly:
- **`.find(pred)`** — returns the **first** matching element, or `undefined` if none matches.
- **`.some(pred)`** — returns `true` if **at least one** element matches (short-circuits immediately).
- **`.every(pred)`** — returns `true` if **all** elements match.

<!-- page -->

## Complete Worked Example

```js
const items = [
  { name: "Bandages", stock: 40, price: 3.5 },
  { name: "Masks", stock: 0, price: 7.0 },
  { name: "Gloves", stock: 20, price: 9.5 },
];

const inStockNames = items
  .filter((i) => i.stock > 0)
  .map((i) => i.name.toUpperCase());

const outOfStock = items.some((i) => i.stock === 0);
const missing = items.find((i) => i.name === "Thermometer");

console.log(inStockNames);
console.log("Any out of stock:", outOfStock);
console.log("Found:", missing ?? "Not in catalog");
```

**Console output:**
```text
[ 'BANDAGES', 'GLOVES' ]
Any out of stock: true
Found: Not in catalog
```

<!-- page -->

## The `.find()` `undefined` Trap

**Watch out:**
- **Reading a property on `.find()` without checking for `undefined`:**
```js
const items = [{ name: "Bandages", price: 3.5 }];
// BROKEN: items.find(...) returns undefined -> TypeError: Cannot read properties of undefined!
// console.log(items.find((i) => i.name === "Gloves").price);
console.log(items.find((i) => i.name === "Gloves")?.price ?? 0); // 0 (safe!)
```

## Key Points
- Chain `.filter().map().reduce()` to keep transformations declarative and mutation-free.
- Use `.some()` / `.every()` for boolean checks and `.find()` for the first match.
- Guard `.find()` results against `undefined` with optional chaining `?.` and `??`.

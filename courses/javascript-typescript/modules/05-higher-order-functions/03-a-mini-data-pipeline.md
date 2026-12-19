# Mini-Pipeline: Clean, Filter, Group, and Summarize

Combining `.map()`, `.filter()`, and `.reduce()` lets you build clean, testable **data pipelines** in pure JavaScript — just like the Python data pipelines you wrote earlier, without mutating the raw input array.

<!-- page -->

## Complete Worked Example

```js
const rawSales = [
  { dept: " first aid ", amount: 12 },
  { dept: "Lab", amount: -5 },        // invalid negative -> drop
  { dept: "FIRST AID", amount: 18 },
  { dept: "lab", amount: 40 },
];

const totalsByDept = rawSales
  .filter((r) => r.amount > 0)
  .map((r) => ({ dept: r.dept.trim().toLowerCase(), amount: r.amount }))
  .reduce((acc, r) => {
    acc[r.dept] = (acc[r.dept] ?? 0) + r.amount;
    return acc;
  }, {});

console.log(totalsByDept);
```

**Console output:**
```text
{ 'first aid': 30, lab: 40 }
```

<!-- page -->

## Pipeline Mutation Trap

**Watch out:**
- **Mutating elements inside `.map()`:**
```js
// BROKEN: modifies the original objects in rawSales!
// rawSales.map((r) => { r.dept = r.dept.trim(); return r; });
// RIGHT: return a fresh object copy { ...r, dept: r.dept.trim() }
```

## Key Points
- Structure multi-step pipelines cleanly: `filter` invalid rows → `map` to normalized copies → `reduce` into summary totals.
- Always return new objects inside `.map()` instead of mutating caller inputs.

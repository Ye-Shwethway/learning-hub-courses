# Capstone Part 3: Typed Summary Report & Review

Finish the capstone by assembling a typed **`SummaryReport`** combining total revenue, top-earning department (breaking ties alphabetically), and low-stock item names, then formatting a crisp text report!

<!-- page -->

## Complete Worked Example

```ts
export interface SummaryReport {
  totalRevenue: number;
  topDept: string | null;
  lowStockCount: number;
}

export function formatReport(r: SummaryReport): string {
  const leader = r.topDept ?? "None";
  return `Total: $${r.totalRevenue.toFixed(2)} | Top: ${leader} | Low stock: ${r.lowStockCount}`;
}

console.log(formatReport({ totalRevenue: 114.5, topDept: "Diagnostics", lowStockCount: 2 }));
```

**Console output:**
```text
Total: $114.50 | Top: Diagnostics | Low stock: 2
```

<!-- page -->

## Empty-Report Edge-Case Trap

**Watch out:**
- **Assuming `sales` is always non-empty when picking `topDept`:**
```ts
// BROKEN on empty revenue object: Object.entries({})[0] is undefined!
// RIGHT: type topDept as `string | null` and return `null` when there are no sales!
```

## Key Points
- Type your final report shape explicitly (`SummaryReport`) including nullable fields (`topDept: string | null`) for empty inputs.
- Combine `tsc --strict` compile-time safety with edge-case runtime tests (`[]` sales, tie-breaks) before shipping.

# Migrating a JavaScript Program to Strict TypeScript

In real projects, you often inherit plain JavaScript and migrate it to TypeScript one file at a time:
1. Define **`interface`** types for your domain records (`Order`, `Patient`).
2. Annotate every function's parameters and return type.
3. Let `tsc --strict` point out every hidden `undefined`, misspelled property (`o.pirce` vs `o.price`), or unhandled edge case — fix the real bugs instead of silencing them with `any`!

<!-- page -->

## Complete Worked Example: Before (Buggy JS) → After (Strict TS)

```ts
// Migrated from JS: interface immediately catches `o.pirce` typo & missing discount!
export interface Order {
  item: string;
  price: number;
  qty: number;
  discountPct?: number;
}

export function netTotal(o: Order): number {
  const gross = o.price * o.qty;
  const pct = o.discountPct ?? 0;
  return Number((gross * (1 - pct / 100)).toFixed(2));
}

console.log(netTotal({ item: "Gloves", price: 10, qty: 3, discountPct: 10 }));
console.log(netTotal({ item: "Gauze", price: 4.25, qty: 2 }));
```

**Console output:**
```text
27
8.5
```

<!-- page -->

## Migration Shortcuts Trap

**Watch out:**
- **Adding `// @ts-ignore` or `: any` during migration:** That defeats the entire migration — the bugs stay hidden! Fix the underlying `undefined` check or typo so `tsc --strict` passes cleanly.

## Key Points
- Migrate JS → TS by defining domain interfaces first, then annotating function signatures and resolving every `--strict` diagnostic honestly.
- `tsc --strict` catches misspelled field names and missing optional-field fallbacks before tests even run.

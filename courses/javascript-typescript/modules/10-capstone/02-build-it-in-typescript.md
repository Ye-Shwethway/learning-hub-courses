# Capstone Part 2: Pure Inventory & Sales Operations

Now implement the core pure operations on `readonly ClinicItem[]` and `readonly Sale[]` without ever mutating caller inputs:
- **`applySale(items, sale)`:** returns a **new** array where the matching item's `stock` is reduced by `sale.qty` (throwing `new Error("Insufficient stock")` if `sale.qty > item.stock`).
- **`revenueByDept(items, sales)`:** joins each sale to its item by `id` and sums `item.price * sale.qty` into a `Record<string, number>`.

<!-- page -->

## Complete Worked Example

```ts
export interface ClinicItem { readonly id: number; name: string; dept: string; price: number; stock: number; }
export interface Sale { itemId: number; qty: number; }

export function lowStockNames(items: readonly ClinicItem[], threshold: number): string[] {
  return items.filter((i) => i.stock <= threshold).map((i) => i.name);
}

const inv: ClinicItem[] = [
  { id: 1, name: "Bandages", dept: "First Aid", price: 3.5, stock: 40 },
  { id: 2, name: "Masks", dept: "Hygiene", price: 7.0, stock: 0 },
];
console.log(lowStockNames(inv, 5));
```

**Console output:**
```text
[ 'Masks' ]
```

<!-- page -->

## Mutating Inventory Trap

**Watch out:**
- **Mutating `item.stock -= sale.qty` directly inside `.map()`:** That silently corrupts the caller's original `items` array! Always return `{ ...item, stock: item.stock - sale.qty }`.

## Key Points
- Keep inventory operations pure by returning fresh arrays and `{ ...item }` copies.
- Throw a descriptive `Error` when a sale exceeds available stock.

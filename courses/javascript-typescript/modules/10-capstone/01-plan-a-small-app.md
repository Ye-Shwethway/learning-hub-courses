# Capstone Part 1: Domain Types & Validation

In this 3-part TypeScript capstone, you build a complete, strictly typed **Clinic Inventory & Sales Tracker** from scratch:
- **Part 1 (this lesson):** define domain types (`Department`, `ClinicItem`, `Sale`) and pure validation helpers.
- **Part 2:** implement non-mutating stock updates, low-stock alerts, and grouped department revenue.
- **Part 3:** build the typed summary report and formatted output.

Designing the **types first** acts as an executable specification — `tsc --strict` checks every module against your domain contract!

<!-- page -->

## Complete Worked Example

```ts
export type Department = "First Aid" | "Diagnostics" | "Hygiene";

export interface ClinicItem {
  readonly id: number;
  name: string;
  dept: Department;
  price: number;
  stock: number;
}

export function isValidItem(item: ClinicItem): boolean {
  return item.name.trim().length > 0 && item.price > 0 && item.stock >= 0;
}

const sample: ClinicItem = { id: 1, name: "Bandages", dept: "First Aid", price: 3.5, stock: 40 };
console.log(sample.name, isValidItem(sample));
```

**Console output:**
```text
Bandages true
```

<!-- page -->

## Domain Modeling Traps

**Watch out:**
- **Allowing `dept: string` instead of a literal union:** `dept: string` lets `"Frist Aid"` slip past `tsc` and splits your revenue report into two broken buckets! Use `type Department = "First Aid" | "Diagnostics" | "Hygiene"`.

## Key Points
- Start every TypeScript application by defining clean, strict domain interfaces and literal union types.
- Pair compile-time types (shapes) with runtime validators (`price > 0`, `stock >= 0`) for numeric invariants.

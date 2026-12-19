# Generics: Reusable Type-Safe Helpers

Without **generics**, a helper like `first(items)` would either only work on `number[]` or fall back to `any[]` (losing all type safety). A **type parameter `<T>`** lets one function work for *any* type while preserving the exact type of what goes in and comes out:

```ts
export function firstOrNull<T>(items: T[]): T | null {
  return items.length > 0 ? items[0] : null;
}
```

Pass `number[]` → return type is automatically `number | null`. Pass `string[]` → return type is automatically `string | null`!

<!-- page -->

## Complete Worked Example

```ts
export interface Box<T> {
  value: T;
  label: string;
}

export function wrap<T>(value: T, label: string): Box<T> {
  return { value, label };
}

const numBox = wrap(42, "Age");
const strBox = wrap("Yangon", "City");
console.log(numBox.label, numBox.value + 1);
console.log(strBox.label, strBox.value.toUpperCase());
```

**Console output:**
```text
Age 43
City YANGON
```

Notice `numBox.value` stays a `number` (so `+ 1` compiles) and `strBox.value` stays a `string` (so `.toUpperCase()` compiles)!

<!-- page -->

## Generic Over-Use Trap

**Watch out:**
- **Using `any` instead of `<T>`:**
```ts
// BROKEN: loses the element type on return!
function badFirst(items: any[]): any { return items[0]; }
// RIGHT: <T> preserves the caller's exact element type!
function first<T>(items: T[]): T | undefined { return items[0]; }
```

## Key Points
- Type parameters `<T>` preserve caller types across reusable functions and interfaces.
- TypeScript usually infers `<T>` from the arguments automatically.

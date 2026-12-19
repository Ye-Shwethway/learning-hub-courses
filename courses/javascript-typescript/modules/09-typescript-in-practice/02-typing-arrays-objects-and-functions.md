# Typing Arrays, Records, and Callback Functions

Three everyday TypeScript collection & function types cover almost all real-world code:
- **Arrays:** `number[]` or `readonly string[]` (prevents accidental `.push()` mutation!).
- **Dictionary / map objects:** **`Record<string, number>`** (every key is a `string`, every value is a `number`).
- **Function types (callbacks):** `(item: T) => boolean` or `(a: number, b: number) => number`.

<!-- page -->

## Complete Worked Example

```ts
export function filterBy<T>(items: readonly T[], pred: (item: T) => boolean): T[] {
  return items.filter(pred);
}

export function indexCounts(words: readonly string[]): Record<string, number> {
  const out: Record<string, number> = {};
  for (const w of words) {
    out[w] = (out[w] ?? 0) + 1;
  }
  return out;
}

console.log(filterBy([1, 5, 10, 2], (n) => n >= 5));
console.log(indexCounts(["flu", "cold", "flu"]));
```

**Console output:**
```text
[ 5, 10 ]
{ flu: 2, cold: 1 }
```

<!-- page -->

## Untyped Empty-Object Trap

**Watch out:**
- **Writing `const counts = {};` without `: Record<string, number>`:**
```ts
// COMPILE ERROR under --strict: Element implicitly has an 'any' type on '{}'
// const counts = {}; counts["flu"] = 1;
// RIGHT: annotate the dictionary shape explicitly
const counts: Record<string, number> = {};
counts["flu"] = 1;
```

## Key Points
- Use `readonly T[]` on parameters when a function must not mutate the caller's array.
- Use `Record<string, V>` for dynamic key-value maps.
- Type callbacks with arrow syntax: `(item: T) => boolean`.

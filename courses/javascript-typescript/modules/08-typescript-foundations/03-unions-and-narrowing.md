# Union Types and Type Narrowing

A **union type** (`string | number`) means a value can be *either* type. Before calling a method specific to one branch (like `.toFixed()` on `number` or `.trim()` on `string`), you must **narrow** the union so TypeScript knows which branch you are in:
- **`typeof x === "string"`** narrows `string | number` to `string`.
- **Discriminated unions** use a shared literal tag (`kind: "ok" | "error"`) so `if (res.kind === "ok")` automatically unlocks `res.value` while the `else` branch unlocks `res.message`!

<!-- page -->

## Complete Worked Example

```ts
export type ParseResult =
  | { kind: "ok"; value: number }
  | { kind: "error"; message: string };

export function formatInput(v: string | number): string {
  if (typeof v === "number") {
    return v.toFixed(2);
  }
  return v.trim().toUpperCase();
}

export function renderResult(r: ParseResult): string {
  return r.kind === "ok" ? `Value: ${r.value}` : `Error: ${r.message}`;
}

console.log(formatInput(12.5));
console.log(formatInput("  rx  "));
console.log(renderResult({ kind: "ok", value: 42 }));
```

**Console output:**
```text
12.50
RX
Value: 42
```

<!-- page -->

## The Type Assertion (`as`) Lying Trap

**Watch out:**
- **Type assertions (`as`) do NOT convert values — they lie to the compiler:**
```ts
// BROKEN: tells TypeScript "trust me, this string is a number" -> CRASHES at runtime!
const bad = ("hello" as unknown as number);
// bad.toFixed(2);  // TypeError: bad.toFixed is not a function!
```
Always narrow with real runtime checks (`typeof`, `Array.isArray`, `in`, or discriminated `kind`) instead of silencing the compiler with `as`!

## Key Points
- Narrow union types with `typeof`, `=== null`, `Array.isArray`, or a discriminated `kind` tag.
- Never use `as` type assertions to fake a type — assertions erase compile-time safety without changing runtime values.

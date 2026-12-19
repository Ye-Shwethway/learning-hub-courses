# Why Types: Annotating JavaScript with TypeScript

**TypeScript** is JavaScript plus a **compile-time type layer**. Before your code ever runs in Node or the browser, the TypeScript compiler (`tsc --strict`) checks every variable, parameter, and return value — catching typos, `null`/`undefined` bugs, and wrong argument types immediately, then erasing the type annotations to emit clean JavaScript.

Core annotations:
- Primitives: `number`, `string`, `boolean`
- Function parameters & return type: `export function lineTotal(price: number, qty: number): number`
- Type inference: `const clinic = "Greenwood";` is automatically inferred as `string`!

<!-- page -->

## Complete Worked Example

```ts
export function lineTotal(price: number, qty: number): number {
  return price * qty;
}

export function formatReceipt(item: string, total: number): string {
  return `${item}: $${total.toFixed(2)}`;
}

const total = lineTotal(4.25, 3);
console.log(formatReceipt("Gauze", total));
```

**Console output (after `tsc --strict` compiles with 0 errors):**
```text
Gauze: $12.75
```

If someone accidentally calls `lineTotal("4.25", 3)`, `tsc --strict` rejects it *before* the code ever runs!

<!-- page -->

## The `any` Escape-Hatch Trap

**Watch out:**
- **Using `any` silently disables ALL type checking:**
```ts
// BROKEN HABIT: `any` tells TypeScript "stop checking me!"
let dose: any = 500;
dose.toUpperCase();   // compiles with 0 errors -> CRASHES at runtime with TypeError!
```
Never reach for `any` to silence a compiler error — use a real type (or `unknown` with narrowing in Lesson 08-03).

## Key Points
- TypeScript checks types at compile time (`tsc --strict`) and emits standard JavaScript.
- Annotate function parameters and return types (`(a: number): number`); let TypeScript infer obvious local variables.
- Avoid `any` — it silently turns off every safety guarantee TypeScript provides.

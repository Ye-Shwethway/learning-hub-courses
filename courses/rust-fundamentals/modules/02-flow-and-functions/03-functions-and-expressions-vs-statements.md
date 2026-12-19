# Functions and Expressions vs Statements

In Rust, every function parameter **must** have an explicit type annotation, and any function returning a value specifies its return type after `->`.

Rust is an **expression-based** language:
- **Statements** perform an action and evaluate to the empty unit type `()` (for example, `let x = 5;`).
- **Expressions** evaluate to a value (for example, `x + 1`, a block `{ let y = 2; y * 3 }`, or an `if`/`match`).

The final expression in a function body — written **without** a trailing semicolon — is its return value. You only need the `return` keyword for early returns.

## Worked Example: Block Expressions and Implicit Return

```rust
fn celsius_to_fahrenheit(c: f64) -> f64 {
    let scaled = {
        let factor = 9.0 / 5.0;
        c * factor
    };
    scaled + 32.0
}

fn main() {
    println!("0C = {:.1}F", celsius_to_fahrenheit(0.0));
    println!("100C = {:.1}F", celsius_to_fahrenheit(100.0));
}
```

**Exact output:**
```text
0C = 32.0F
100C = 212.0F
```

**Trace:**
1. Inside `celsius_to_fahrenheit(100.0)`, the inner `{ ... }` block computes `100.0 * 1.8 = 180.0` (no semicolon on `c * factor`), so `scaled` receives `180.0`.
2. The final line `scaled + 32.0` has no semicolon, so it evaluates to `212.0` and is returned automatically.

<!-- page -->

## Reading the Classic Semicolon Compiler Error

Adding a semicolon to the final line turns the expression into a statement returning `()`:

```rust
// COMPILE ERROR — trailing semicolon turns expression into ()
fn double(x: i32) -> i32 {
    x * 2;
}
```

Compiler output:
```text
error[E0308]: mismatched types
 --> solution.rs:1:22
  |
1 | fn double(x: i32) -> i32 {
  |    ------            ^^^ expected `i32`, found `()`
2 |     x * 2;
  |          - help: remove this semicolon to return this value
```

**Plain-English translation:** You promised `double` returns `i32`, but the `;` threw away `x * 2` and made the block return `()` (nothing). Fix: remove the semicolon (`x * 2`).

> **Watch out:** A stray semicolon on the last line of a function or block is one of the most frequent beginner errors in Rust. When `rustc` says `expected <Type>, found ()`, check the last line for an extra `;`.

<!-- page -->

## Key Points

- Every function parameter requires a type annotation; return types follow `->`.
- Expressions produce values; statements (ending with `;`) produce `()`.
- The final expression in a block or function (no `;`) is returned automatically; use `return` only for early exits.

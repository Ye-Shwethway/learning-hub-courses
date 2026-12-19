# `if let` and `while let`

When you only care about **one** variant of an enum and want to ignore the rest, a full `match` with `_ => ()` feels noisy. Rust gives you two concise shorthands:

- **`if let Pattern = expr { ... }`** — runs the block only if `expr` matches `Pattern` (with an optional `else`).
- **`while let Pattern = expr { ... }`** — keeps looping as long as `expr` continues to match `Pattern` (ideal for draining a stack with `vec.pop()`).

## Worked Example: `if let` and `while let`

```rust
fn main() {
    let config_port: Option<u16> = Some(8443);
    if let Some(p) = config_port {
        println!("using custom port {}", p);
    } else {
        println!("using default port 443");
    }

    let mut stack = vec![10, 20, 30];
    let mut sum = 0;
    while let Some(top) = stack.pop() {
        sum += top;
    }
    println!("sum={} remaining={}", sum, stack.len());
}
```

**Exact output:**
```text
using custom port 8443
sum=60 remaining=0
```

**Trace:**
1. `config_port` is `Some(8443)`, so `if let Some(p) = config_port` binds `p = 8443` and prints `using custom port 8443`.
2. `while let Some(top) = stack.pop()` pops `30`, then `20`, then `10` (adding each to `sum = 60`).
3. On the fourth call, `stack.pop()` returns `None`, which stops the `while let` loop cleanly with `stack.len() == 0`.

<!-- page -->

## The Exhaustiveness Trade-Off

> **Watch out:** `if let` intentionally skips exhaustiveness checking! That is great for `Option<T>` when you only care about `Some`, but for your own multi-variant enums, prefer `match` whenever adding a future variant should force you to update every call site.

<!-- page -->

## Key Points

- `if let Pattern = value { ... }` is concise syntax for matching a single pattern and ignoring the rest.
- `while let Some(x) = stack.pop() { ... }` loops until the pattern stops matching.
- Use `match` instead of `if let` when you want the compiler to enforce handling every enum variant.

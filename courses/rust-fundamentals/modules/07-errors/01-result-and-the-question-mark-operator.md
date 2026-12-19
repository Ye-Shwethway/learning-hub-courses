# `Result<T, E>` and the `?` Operator

Rust has no `try`/`catch` exceptions. Recoverable errors are returned explicitly as a **`Result<T, E>`** enum:
```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```
When a function performs several fallible steps in a row, matching every `Result` manually gets repetitive. The **`?` operator** unwraps `Ok(val)` or immediately returns `Err(e)` from the enclosing function — making error propagation both explicit and concise.

## Worked Example: Parsing and Adding with `?`

```rust
use std::num::ParseIntError;

fn parse_and_add(a: &str, b: &str) -> Result<i32, ParseIntError> {
    let x: i32 = a.trim().parse()?;
    let y: i32 = b.trim().parse()?;
    Ok(x + y)
}

fn main() {
    println!("good={:?}", parse_and_add(" 12 ", "30"));
    println!("bad={}", parse_and_add("12", "oops").is_err());
}
```

**Exact output:**
```text
good=Ok(42)
bad=true
```

**Trace:**
1. `parse_and_add(" 12 ", "30")` trims `" 12 "` -> `"12"`, parses `Ok(12)`, and `?` extracts `12` into `x`.
2. Next, `"30".parse()?` extracts `30` into `y`, and the function returns `Ok(42)`.
3. For `parse_and_add("12", "oops")`, `"oops".parse()` returns `Err(ParseIntError)`, and `?` exits `parse_and_add` immediately with that `Err`, so `.is_err()` is `true`.

<!-- page -->

## Where `?` Is Allowed

> **Watch out:** The `?` operator can only be used inside a function whose return type is compatible (such as `Result` or `Option`). Using `?` inside a plain `fn main()` that returns `()` fails with `error[E0277]: the '?' operator can only be used in a function that returns Result or Option`. Either handle the `Result` with `match`, or give `main` a `Result` return type (`fn main() -> Result<(), Box<dyn std::error::Error>>`).

<!-- page -->

## Key Points

- `Result<T, E>` makes recoverable failure part of a function's type signature.
- `expr?` unwraps `Ok(v)` or returns `Err(e)` early from the current function.
- `?` requires the enclosing function to return a compatible `Result` (or `Option`).

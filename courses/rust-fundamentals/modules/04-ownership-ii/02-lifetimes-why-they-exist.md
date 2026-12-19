# Lifetimes: Why They Exist

Every reference in Rust has a **lifetime** — the region of code for which that reference is guaranteed to point to valid data. Most of the time, Rust infers lifetimes silently (*lifetime elision*).

Lifetimes become visible when a function takes **two or more references** and returns a reference: the compiler cannot tell by inspecting the signature alone which input the returned reference borrows from. A lifetime annotation like `'a` does **not** change how long any value lives — it simply tells the compiler how the returned reference's validity relates to the inputs.

## Worked Example: Compiler Error (`E0106`) and Fix

```rust
// COMPILE ERROR — missing lifetime specifier
fn longest(x: &str, y: &str) -> &str {
    if x.len() >= y.len() { x } else { y }
}
```

Compiler output:
```text
error[E0106]: missing lifetime specifier
 --> main.rs:1:33
  |
1 | fn longest(x: &str, y: &str) -> &str {
  |               ----     ----     ^ expected named lifetime parameter
  |
  = help: this function's return type contains a borrowed value,
          but the signature does not say whether it is borrowed from `x` or `y`
```

**Plain-English translation:** `longest` returns a `&str`, which might come from `x` OR from `y`. The caller needs to know how long the returned slice stays valid. **Fix:** tie `x`, `y`, and the return value together with `'a` — meaning "the returned reference is valid as long as **both** `x` and `y` are valid (the shorter of the two)."

```rust
fn longest<'a>(x: &'a str, y: &'a str) -> &'a str {
    if x.len() >= y.len() { x } else { y }
}

fn main() {
    let a = String::from("clinic");
    let b = String::from("hospital");
    let winner = longest(&a, &b);
    println!("longest={}", winner);
}
```

**Exact output:**
```text
longest=hospital
```

**Trace:**
1. Both `a` and `b` live until the end of `main`.
2. `longest(&a, &b)` returns a `&str` tied to the overlap of `a` and `b`'s lifetimes.
3. `winner` points to `"hospital"` (`len 8 > len 6`) and is printed safely before either `String` drops.

<!-- page -->

## Returning a Reference to a Local Variable Never Works

You cannot "fix" a dangling reference by adding `'a`. If a function creates a `String` inside its body, that `String` drops when the function returns — so returning `&local` is impossible (`error[E0515]`). Return an **owned** `String` instead.

> **Watch out:** Lifetime annotations (`'a`) describe relationships; they never extend how long a value lives. If the borrow checker says a value "does not live long enough" (`E0597`), either move the value to an outer scope or return an owned value (`String`) instead of a reference (`&str`).

<!-- page -->

## Key Points

- Lifetimes guarantee at compile time that no reference can ever dangle.
- Single-input functions usually rely on lifetime elision (no `'a` needed).
- When returning a reference that could come from multiple inputs, annotate `<'a>` to connect input and output lifetimes.
- Never return a reference to a local variable created inside the function — return an owned value instead.

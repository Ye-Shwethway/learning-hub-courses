# `if` and `match` as Expressions

In Rust, `if` and `match` are **expressions**, not just control-flow statements. That means they evaluate to a value that you can bind directly to a `let` variable — replacing the ternary `? :` operator you know from Dart and JavaScript.

Two strict rules apply:
1. An `if` condition must be an explicit `bool` — Rust has no truthiness (`if count` will not compile; write `if count != 0`).
2. All branches of an `if` or `match` expression must evaluate to the **same type**.

## Worked Example: Returning Values from `if` and `match`

```rust
fn main() {
    let temp = 38;
    let status = if temp >= 38 { "fever" } else { "normal" };

    let code = 404;
    let label = match code {
        200 => "ok",
        404 => "not found",
        500..=599 => "server error",
        _ => "other",
    };

    println!("status={} label={}", status, label);
}
```

**Exact output:**
```text
status=fever label=not found
```

**Trace:**
1. `temp >= 38` evaluates to `true`, so the `if` expression yields `"fever"` and binds it to `status`. Both arms are `&str`.
2. `match code` checks arms top-to-bottom: `200` does not match `404`; `404` matches and returns `"not found"`.
3. `500..=599` is an inclusive range pattern; `_` is the catch-all wildcard arm.

<!-- page -->

## Exhaustive `match` Checks

The compiler verifies that every possible value is covered by at least one arm of a `match`.

```rust
// COMPILE ERROR — non-exhaustive match
fn main() {
    let n = 2;
    let word = match n {
        1 => "one",
        2 => "two",
    }; // error[E0004]: non-exhaustive patterns: `i32::MIN..=0_i32` and `3_i32..=i32::MAX` not covered
    println!("{}", word);
}
```

> **Watch out:** `match` arms that do not cover every case will refuse to compile (`E0004`). Unlike a `switch` in JavaScript or Dart that silently falls through when no case matches, Rust forces you to handle every possibility — usually by adding a `_ => ...` wildcard arm for open types like `i32`.

<!-- page -->

## Key Points

- `if` conditions must be `bool` — integers and strings are never implicitly truthy.
- Both `if` and `match` are expressions whose branches must return the same type.
- `match` is exhaustive at compile time; use `_ =>` when matching open domains like integers.

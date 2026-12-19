# `match` in Depth

Rust's pattern matching goes far beyond simple value equality. Inside `match` arms you can combine:
- **Or-patterns (`|`):** `1 | 2 | 3 => ...`
- **Range patterns (`..=`):** `'a'..='z' => ...`
- **Match guards (`if`):** `Some(n) if n > 100 => ...`
- **Destructuring:** unpack tuples `(x, y)`, structs `Point { x, y }`, and nested enums directly in the pattern.

## Worked Example: Guards, Or-Patterns, and Destructuring

```rust
fn classify_reading(reading: Option<i32>) -> &'static str {
    match reading {
        None => "missing",
        Some(n) if n < 0 => "invalid",
        Some(0 | 1) => "idle",
        Some(2..=79) => "normal",
        Some(_) => "high",
    }
}

fn main() {
    for sample in [None, Some(-5), Some(1), Some(42), Some(95)] {
        println!("{:?} -> {}", sample, classify_reading(sample));
    }
}
```

**Exact output:**
```text
None -> missing
Some(-5) -> invalid
Some(1) -> idle
Some(42) -> normal
Some(95) -> high
```

**Trace:**
1. `None` hits arm 1 -> `"missing"`.
2. `Some(-5)` matches `Some(n)` and passes the guard `n < 0` -> `"invalid"`.
3. `Some(1)` fails `n < 0`, then matches the or-pattern `Some(0 | 1)` -> `"idle"`.
4. `Some(42)` matches the range `Some(2..=79)` -> `"normal"`.
5. `Some(95)` falls through to `Some(_)` -> `"high"`. Every `Option<i32>` case is exhaustively covered.

<!-- page -->

## Arm Ordering Matters

`match` evaluates arms strictly **from top to bottom** and executes the **first** arm that matches.

> **Watch out:** Placing a catch-all arm like `_ => ...` or `Some(_) => ...` **above** more specific arms makes the later arms unreachable! Always order patterns from most specific to most general, and pay attention to Rust's `unreachable pattern` compiler warnings.

<!-- page -->

## Key Points

- Combine `|` (or-patterns), `..=` (ranges), destructuring, and `if` match guards for expressive, readable branching.
- Arms are checked top-to-bottom; put specific patterns before wildcards (`_`).
- The compiler still enforces exhaustiveness even when match guards are present.

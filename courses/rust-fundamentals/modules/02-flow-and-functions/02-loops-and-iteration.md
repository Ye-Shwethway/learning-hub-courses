# Loops and Iteration

Rust provides three loop constructs:
- `loop { ... }` — repeats forever until `break`. Uniquely, `loop` is an expression: `break value;` returns `value` from the loop!
- `while condition { ... }` — repeats while `condition` is `true`.
- `for item in iterable { ... }` — iterates safely over ranges (`0..5`, `1..=5`) or collections without manual index bugs.

You can also attach a **loop label** like `'outer: loop { ... }` to break out of an outer loop from inside an inner loop.

## Worked Example: `loop` Returning a Value and `for` Over Ranges

```rust
fn main() {
    let mut n = 1;
    let first_over_50 = loop {
        n *= 2;
        if n > 50 {
            break n;
        }
    };

    let mut sum = 0;
    for i in 1..=5 {
        sum += i;
    }

    println!("first_over_50={} sum={}", first_over_50, sum);
}
```

**Exact output:**
```text
first_over_50=64 sum=15
```

**Trace:**
1. `n` doubles each iteration: `2 -> 4 -> 8 -> 16 -> 32 -> 64`.
2. When `n` reaches `64` (`> 50`), `break n;` exits the `loop` and yields `64` to `first_over_50`.
3. `for i in 1..=5` iterates `i` through `1, 2, 3, 4, 5` (inclusive), accumulating `sum = 15`.

<!-- page -->

## Half-Open vs Inclusive Ranges

`a..b` is **half-open** (includes `a`, excludes `b`). `a..=b` is **inclusive** (includes both `a` and `b`).

> **Watch out:** Off-by-one errors happen easily when you forget the `=` in `1..=n`. `for i in 1..5` runs for `1, 2, 3, 4` and stops **before** `5`. Also note that `break value;` only works in `loop`, not in `while` or `for` (which might run zero times and therefore have no guaranteed value to return).

<!-- page -->

## Key Points

- `loop` can return a value via `break value;` because the compiler knows it runs until a `break`.
- `while` repeats as long as a `bool` condition holds.
- `for x in a..b` excludes `b`; `for x in a..=b` includes `b`.
- Prefer `for` over index-based `while` loops to avoid off-by-one and out-of-bounds bugs.

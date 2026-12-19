# Iterators

Rust's **`Iterator`** trait lets you express data pipelines cleanly — and the compiler optimizes them into loops just as fast as hand-written C (*zero-cost abstractions*).

Every collection offers three ways to iterate, matching Rust's three ownership modes:
- `.iter()` — yields `&T` (shared borrow; collection stays intact).
- `.iter_mut()` — yields `&mut T` (mutable borrow; edit in place).
- `.into_iter()` — yields `T` (takes ownership and consumes the collection).

You chain **lazy adaptors** (`.filter(...)`, `.map(...)`, `.take(...)`) and finish with a **consuming adaptor** (`.collect::<Vec<_>>()`, `.sum()`, `.count()`, `.any(...)`).

## Worked Example: Lazy Pipeline with `filter`, `map`, and `sum`

```rust
fn main() {
    let readings = vec![12, -4, 25, 0, 18];

    let doubled_positives: Vec<i32> = readings
        .iter()
        .filter(|&&x| x > 0)
        .map(|&x| x * 2)
        .collect();

    let total: i32 = doubled_positives.iter().sum();

    println!("doubled={:?} total={}", doubled_positives, total);
}
```

**Exact output:**
```text
doubled=[24, 50, 36] total=110
```

**Trace:**
1. `readings.iter()` yields `&i32` references without moving `readings`.
2. `.filter(|&&x| x > 0)` keeps only `12`, `25`, and `18` (skipping `-4` and `0`).
3. `.map(|&x| x * 2)` transforms them to `24`, `50`, and `36`.
4. `.collect()` drives the lazy pipeline and materializes a `Vec<i32>`; `.iter().sum()` adds `24 + 50 + 36 = 110`.

<!-- page -->

## Iterators Are Lazy Until Consumed

> **Watch out:** Iterator adaptors do **nothing** until a consumer pulls items through them! Writing `nums.iter().map(|x| x + 1);` without `.collect()`, `.sum()`, or a `for` loop triggers a compiler warning (`unused Map that must be used`) and never executes the closure.

<!-- page -->

## Key Points

- Choose `.iter()` (`&T`), `.iter_mut()` (`&mut T`), or `.into_iter()` (`T`) based on ownership needs.
- Adaptors (`.map`, `.filter`, `.enumerate`) are lazy and build a pipeline without intermediate allocations.
- Consumers (`.collect()`, `.sum()`, `.count()`, `.fold()`) drive execution and produce the final result.

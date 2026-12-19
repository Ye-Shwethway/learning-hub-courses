# Scalar Types and Operators

Rust is statically typed, meaning every value has a known type at compile time. Its four primary **scalar** (single-value) types are:

- **Integers:** signed (`i8`, `i16`, `i32`, `i64`, `isize`) and unsigned (`u8`, `u16`, `u32`, `u64`, `usize`). Default integer type is `i32`.
- **Floating-point:** `f32` and `f64` (default `f64`).
- **Booleans:** `bool` (`true` or `false`).
- **Characters:** `char` (4-byte Unicode scalar value, written in single quotes like `'A'` or `'🦀'`).

Rust never silently converts between numeric types. To combine an `i32` and an `f64`, you must convert explicitly with `as`.

## Worked Example: Arithmetic, Casting, and Safe Overflow

```rust
fn main() {
    let total: i32 = 17;
    let people: i32 = 5;
    let whole_share = total / people;
    let remainder = total % people;
    let exact = total as f64 / people as f64;

    let max_byte: u8 = 255;
    let wrapped = max_byte.wrapping_add(1);
    let checked = max_byte.checked_add(1);

    println!("share={} rem={} exact={:.1}", whole_share, remainder, exact);
    println!("wrapped={} checked={:?}", wrapped, checked);
}
```

**Exact output:**
```text
share=3 rem=2 exact=3.4
wrapped=0 checked=None
```

**Trace:**
1. `17 / 5` performs integer division and truncates toward zero, giving `3`; `17 % 5` gives remainder `2`.
2. `total as f64 / people as f64` casts both operands to `f64` first, yielding `3.4` (`{:.1}` formats to 1 decimal place).
3. `255u8.wrapping_add(1)` explicitly wraps around to `0`, while `checked_add(1)` returns `None` to signal overflow safely.

<!-- page -->

## Debug vs Release Integer Overflow

> **Watch out:** Integer overflow behaves differently in debug builds vs release builds! Writing `let x: u8 = 255; let y = x + 1;` **panics** in a debug build (what `rustc` produces by default), but in a `--release` build (`rustc -O`) it silently **wraps** around to `0` using two's complement! Never rely on accidental overflow — use `.checked_add()`, `.saturating_add()`, or `.wrapping_add()` whenever overflow is possible.

<!-- page -->

## Key Points

- The four scalar families are integers (default `i32`), floats (default `f64`), `bool`, and 4-byte Unicode `char`.
- Integer division truncates toward zero; use explicit `as f64` casts for floating-point division.
- Rust forbids implicit numeric widening — mixed-type arithmetic requires explicit `as` conversion.
- Plain `+`/`*` overflow panics in debug mode and wraps in release mode; use `checked_*`, `saturating_*`, or `wrapping_*` for explicit intent.

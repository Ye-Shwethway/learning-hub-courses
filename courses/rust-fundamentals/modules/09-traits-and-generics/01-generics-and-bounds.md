# Generics and Trait Bounds

**Generics** let you write one function or struct that works for many concrete types without duplicating code (`fn max_item<T: PartialOrd>(...)`, `struct Pair<T> { first: T, second: T }`).

Unlike languages with runtime boxing, Rust uses **monomorphization**: at compile time, `rustc` generates specialized machine code for each concrete type you actually use (`max_item::<i32>`, `max_item::<f64>`). That means generics have **zero runtime overhead**.

To perform operations on `T` (like comparing with `>` or printing with `{}`), you must declare **trait bounds** (e.g. `T: PartialOrd` or `where T: Display + Clone`) so the compiler verifies at the call site that `T` supports those operations.

## Worked Example: Generic Function with Trait Bounds

```rust
fn largest<T: PartialOrd>(items: &[T]) -> Option<&T> {
    let mut best = items.first()?;
    for item in &items[1..] {
        if item > best {
            best = item;
        }
    }
    Some(best)
}

fn main() {
    let nums = [14, 92, 7, 53];
    let words = ["beta", "omega", "alpha"];
    println!("max_num={:?}", largest(&nums));
    println!("max_word={:?}", largest(&words));
}
```

**Exact output:**
```text
max_num=Some(92)
max_word=Some("omega")
```

**Trace:**
1. `largest(&nums)` instantiates `T = i32` (which implements `PartialOrd`), scans `14 -> 92 -> 7 -> 53`, and returns `Some(&92)` with zero copying!
2. `largest(&words)` instantiates `T = &str` (also `PartialOrd`), compares lexicographically, and returns `Some(&"omega")`.
3. Returning `Option<&T>` avoids requiring `T: Copy` and handles empty slices safely.

<!-- page -->

## Missing Trait Bounds

> **Watch out:** Inside a generic function `fn largest<T>(items: &[T])`, you cannot write `item > best` without adding `T: PartialOrd`! Rust type-checks generic bodies **once** against their declared bounds (unlike C++ templates), so `rustc` rejects `>` with `error[E0369]: binary operation '>' cannot be applied to type '&T'` until you add the bound.

<!-- page -->

## Key Points

- Generics (`<T>`) eliminate code duplication across structs and functions with zero runtime cost via monomorphization.
- Trait bounds (`T: PartialOrd`, or `where` clauses) declare the exact capabilities `T` must provide.
- Returning `Option<&T>` from generic search functions avoids unnecessary `Copy`/`Clone` bounds and handles empty inputs safely.

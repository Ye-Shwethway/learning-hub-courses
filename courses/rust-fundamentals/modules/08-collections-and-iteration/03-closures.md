# Closures

A **closure** is an anonymous function written `|params| body` that can **capture variables from its surrounding scope**. Rust infers parameter and return types from how the closure is used.

Rust automatically chooses the least restrictive capture mode needed:
1. **Immutable borrow (`&T`)** — if the closure only reads captured variables (`Fn`).
2. **Mutable borrow (`&mut T`)** — if the closure mutates captured variables (`FnMut`).
3. **Move ownership (`T`)** — if the closure consumes captured values (`FnOnce`), or when you explicitly write `move |...| ...` (essential when returning a closure or sending it to another thread).

## Worked Example: Capturing by Borrow, Mutable Borrow, and `move`

```rust
fn apply_twice<F: Fn(i32) -> i32>(x: i32, f: F) -> i32 {
    f(f(x))
}

fn main() {
    let offset = 3;
    let add_offset = |n| n + offset; // borrows &offset
    println!("twice={}", apply_twice(10, add_offset));

    let mut hits = 0;
    let mut record = || hits += 1; // borrows &mut hits
    record();
    record();
    println!("hits={}", hits);

    let prefix = String::from("LOG:");
    let tagger = move |msg: &str| format!("{}{}", prefix, msg);
    println!("{}", tagger("started"));
}
```

**Exact output:**
```text
twice=16
hits=2
LOG:started
```

**Trace:**
1. `add_offset` captures `&offset` (`3`), so `apply_twice(10, add_offset)` computes `(10 + 3) + 3 = 16`.
2. `record` captures `&mut hits` and must itself be `let mut record`. Calling it twice increments `hits` to `2`; after its last call, the mutable borrow ends (NLL) so `println!("hits={}", hits)` succeeds.
3. `tagger` uses `move` to take ownership of `prefix` (`String`) directly into the closure.

<!-- page -->

## Closure Borrows Obey the Borrow Checker

> **Watch out:** A closure that mutates a captured variable holds an active `&mut` borrow from its definition until its **last call**. Trying to `println!("{}", hits)` *between* two calls to `record()` fails with `error[E0502]: cannot borrow hits as immutable because it is also borrowed as mutable`!

<!-- page -->

## Key Points

- Closures use `|args| expr` syntax and capture surrounding variables automatically.
- Rust's three closure traits mirror ownership: `Fn` (shared borrow), `FnMut` (mutable borrow), and `FnOnce` (consumes captured values).
- Add the `move` keyword before `|...|` to force the closure to take ownership of captured variables.

# Variables, Mutability, and Shadowing

In Rust, variables declared with `let` are **immutable by default**. Once you bind a value to a name, you cannot reassign it unless you explicitly opt in with `let mut`. This default nudges you toward safer code where data only changes when you say so.

Rust also supports **constants** (`const MAX_USERS: u32 = 100;`), which must always carry an explicit type annotation and can never be `mut`, and **shadowing**, where a new `let` binding reuses an earlier name in the same scope.

## Worked Example: Mutability vs Shadowing

```rust
fn main() {
    let mut score = 10;
    score = score + 5;

    let spaces = "   ";
    let spaces = spaces.len();

    println!("score={} spaces={}", score, spaces);
}
```

**Exact output:**
```text
score=15 spaces=3
```

**Trace:**
1. `let mut score = 10;` creates a mutable integer binding.
2. `score = score + 5;` updates `score` in place to `15`.
3. `let spaces = "   ";` binds `spaces` to a 3-character string slice (`&str`).
4. `let spaces = spaces.len();` **shadows** the previous binding with a brand-new immutable binding of type `usize` holding `3`.
5. `println!` outputs `score=15 spaces=3`.

<!-- page -->

## Shadowing Is Not Mutation

Shadowing creates a **new variable** that happens to have the same name, so it can even change the value's type. A `mut` variable can change its value, but its type is locked forever.

```rust
// COMPILE ERROR — mut cannot change type
fn main() {
    let mut spaces = "   ";
    spaces = spaces.len(); // error[E0308]: mismatched types (expected `&str`, found `usize`)
}
```

> **Watch out:** Do not mistake shadowing for mutation. If you write `let x = 5; let x = x + 1;`, the second `let` creates a fresh immutable variable — it does not mutate the first one. Conversely, if you forget `let` on a non-`mut` variable (`x = x + 1;`), `rustc` rejects it with `cannot assign twice to immutable variable`.

<!-- page -->

## Key Points

- `let` bindings are immutable by default; add `mut` (`let mut x = ...;`) when reassignment is intentional.
- `const` requires a type annotation and a compile-time constant expression, and can never be `mut`.
- Shadowing (`let x = ...;` again) creates a new variable and may change its type; mutating a `mut` variable cannot change its type.

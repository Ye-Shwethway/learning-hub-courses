# References and Borrowing

Moving a `String` into a function and returning it back just to measure its length is clumsy, and cloning wastes memory. Instead, Rust lets you pass a **reference** (`&T`), which **borrows** a value without taking ownership.

When the reference goes out of scope, nothing is dropped — the original owner still owns the value.

## Worked Example: Borrowing Without Moving

```rust
fn count_bytes(text: &String) -> usize {
    text.len()
}

fn main() {
    let name = String::from("ClinicServer");
    let len = count_bytes(&name);
    println!("{} has {} bytes", name, len);
}
```

**Exact output:**
```text
ClinicServer has 12 bytes
```

**Trace:**
1. `name` owns the heap `String` `"ClinicServer"`.
2. `&name` creates a shared (immutable) reference pointing to `name` and passes it to `count_bytes`.
3. `count_bytes` reads `text.len()` (`12`) and returns it; `text` goes out of scope without freeing `name`.
4. Back in `main`, `name` is still owned and valid, so `println!` prints `ClinicServer has 12 bytes`.

<!-- page -->

## Compiler Error: Mutating Through a Shared Reference

Shared references (`&T`) are **read-only** by default:

```rust
// COMPILE ERROR — cannot mutate through &String
fn shout(s: &String) {
    s.push('!');
}
```

Compiler output:
```text
error[E0596]: cannot borrow `*s` as mutable, as it is behind a `&` reference
 --> main.rs:2:5
  |
1 | fn shout(s: &String) {
  |             ------- help: consider changing this to be a mutable reference: `&mut String`
2 |     s.push('!');
  |     ^ `s` is a `&` reference, so the data it refers to cannot be borrowed as mutable
```

**Plain-English translation:** `shout` only asked for read-only access (`&String`), so calling `s.push('!')` violates the borrow contract. **Fix:** either change the parameter to `&mut String` (covered next lesson) or return a newly built `String` without mutating the borrowed one.

> **Watch out:** Just like variables, references are immutable by default. Passing `&x` lets a function read `x`, never modify it — even if the owner `x` was declared `let mut x`.

<!-- page -->

## Key Points

- `&value` creates a shared (immutable) reference — you borrow the value without moving ownership.
- When a reference goes out of scope, the underlying value is **not** dropped.
- You can have as many simultaneous shared `&T` references to a value as you want because none of them can mutate it.
- Attempting to mutate through `&T` triggers `error[E0596]`.

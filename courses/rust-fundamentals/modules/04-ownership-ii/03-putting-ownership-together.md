# Putting Ownership Together

You now have the full ownership toolkit. When designing any Rust function, ask one question about each parameter: **what does the function need to do with it?**

- Only **read** it? Borrow it: `&str`, `&[T]`, `&T`.
- **Modify** it in place? Mutably borrow it: `&mut String`, `&mut Vec<T>`.
- **Consume** or store it permanently? Take ownership: `String`, `Vec<T>`.

## Worked Example: Holding a Reference Across a `Vec` Mutation (`E0502`)

A classic real-world borrow-checker fight is pushing to a `Vec` while iterating over it by reference:

```rust
// COMPILE ERROR — mutating Vec while iterating over shared references
fn main() {
    let mut nums = vec![1, 2, 3];
    for n in &nums {
        if *n % 2 == 0 {
            nums.push(*n * 10);
        }
    }
}
```

Compiler output:
```text
error[E0502]: cannot borrow `nums` as mutable because it is also borrowed as immutable
 --> main.rs:5:13
  |
3 |     for n in &nums {
  |              -----
  |              |
  |              immutable borrow occurs here
  |              immutable borrow later used here
4 |         if *n % 2 == 0 {
5 |             nums.push(*n * 10);
  |             ^^^^^^^^^^^^^^^^^^ mutable borrow occurs here
```

**Plain-English translation:** `for n in &nums` holds an immutable borrow of `nums` for the whole loop. Calling `nums.push(...)` might reallocate the vector's buffer to a new memory address, invalidating the loop's pointer! **Fix:** collect the new items first, then extend `nums` after the read loop ends.

```rust
fn main() {
    let mut nums = vec![1, 2, 3, 4];
    let mut extras = Vec::new();
    for &n in &nums {
        if n % 2 == 0 {
            extras.push(n * 10);
        }
    }
    nums.extend(extras);
    println!("{:?}", nums);
}
```

**Exact output:**
```text
[1, 2, 3, 4, 20, 40]
```

**Trace:**
1. The `for &n in &nums` loop borrows `nums` read-only and pushes `20` and `40` into the separate `extras` vector.
2. When the loop finishes, the immutable borrow of `nums` ends.
3. `nums.extend(extras)` mutably borrows `nums`, appends `20` and `40`, and moves `extras` into it.

<!-- page -->

## Designing Clean Ownership Boundaries

> **Watch out:** Holding a reference into a `Vec` (whether an iterator or `let first = &v[0];`) across a `.push()` is rejected because `push` may reallocate the heap buffer. Separate the **read phase** from the **write phase** — compute values or indices first, then mutate once the shared borrow has ended.

<!-- page -->

## Key Points

- Choose parameter types by need: `&T` / `&str` / `&[T]` to read, `&mut T` to mutate, `T` to consume.
- Never mutate a `Vec` while holding an active reference or iterator into it (`E0502`).
- Separating read phases from write phases resolves most borrow-checker conflicts cleanly with zero unnecessary cloning.

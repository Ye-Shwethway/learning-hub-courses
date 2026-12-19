# What Ownership Is and Move Semantics

Ownership is the heart of Rust. Instead of a garbage collector (like Dart or Python) or manual `free()` calls (like C), Rust enforces three compile-time rules:

1. Every value in Rust has a single **owner** variable.
2. There can only be **one owner at a time**.
3. When the owner goes out of scope, the value is **dropped** (its heap memory is freed immediately).

Small, fixed-size stack types (`i32`, `f64`, `bool`, `char`) implement the **`Copy`** trait, so assigning `let y = x;` copies the bits and keeps both `x` and `y` valid. Heap-allocated types like `String` do **not** implement `Copy`: assigning `let s2 = s1;` **moves** ownership from `s1` to `s2`, invalidating `s1`.

## Worked Example: Compiler Error (Use-After-Move) and Fix

First, see what happens if you try to use a `String` after moving it:

```rust
// COMPILE ERROR — use after move
fn main() {
    let s1 = String::from("hospital");
    let s2 = s1;
    println!("s1={} s2={}", s1, s2);
}
```

Compiler output:
```text
error[E0382]: borrow of moved value: `s1`
 --> main.rs:4:29
  |
2 |     let s1 = String::from("hospital");
  |         -- move occurs because `s1` has type `String`, which does not implement the `Copy` trait
3 |     let s2 = s1;
  |              -- value moved here
4 |     println!("s1={} s2={}", s1, s2);
  |                             ^^ value borrowed here after move
```

**Plain-English translation:** `s1` owned a heap buffer containing `"hospital"`. Line 3 handed that ownership to `s2` so both variables wouldn't double-free the same buffer at the end of `main`. Because `s1` no longer owns anything, line 4 cannot read it.

**Fix** (when you genuinely need two independent heap copies, call `.clone()`):

```rust
fn main() {
    let s1 = String::from("hospital");
    let s2 = s1.clone();
    println!("s1={} s2={}", s1, s2);
}
```

**Exact output:**
```text
s1=hospital s2=hospital
```

**Trace:**
1. `s1` allocates `"hospital"` on the heap.
2. `s1.clone()` allocates a second, independent heap buffer for `s2`.
3. Both `s1` and `s2` are valid owners and print cleanly; at the end of `main`, each drops its own buffer.

<!-- page -->

## Move Semantics in Function Calls and `.clone()` Cost

Passing a `String` by value to a function (`take_ownership(s)`) moves it just like `let s2 = s1;`. Returning a `String` from a function moves ownership back to the caller.

> **Watch out:** Never treat `.clone()` as free! Calling `.clone()` on a `String` or `Vec` allocates new heap memory and copies every byte. It is the right fix when you truly need two independent owners, but in the next lesson you will learn **borrowing** (`&T`), which lets functions read data with zero copying.

<!-- page -->

## Key Points

- Every value has one owner; when the owner leaves scope, Rust drops the value automatically.
- `Copy` types (`i32`, `bool`, `f64`, `char`) copy on assignment; heap types like `String` **move** ownership.
- `error[E0382]` means you used a value after moving it into another variable or function.
- `.clone()` makes an explicit deep copy on the heap — convenient, but not free.

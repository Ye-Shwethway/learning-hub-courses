# Mutable vs Shared Borrows

To let a function modify a borrowed value in place, pass a **mutable reference** (`&mut T`). The owner itself must be declared `let mut`.

To prevent data races and invalidated pointers at compile time, the borrow checker enforces one golden rule (**aliasing XOR mutability**):

> At any given moment, you may have **either** any number of shared references (`&T`) **or** exactly **one** mutable reference (`&mut T`) — never both active at the same time.

A borrow's lifetime ends at its **last use** (called *Non-Lexical Lifetimes*, NLL), not necessarily at the closing `}` of the block.

## Worked Example: Compiler Error (Two Mutable Borrows) and Fix

```rust
// COMPILE ERROR — two active mutable borrows
fn main() {
    let mut s = String::from("alert");
    let r1 = &mut s;
    let r2 = &mut s;
    println!("{} {}", r1, r2);
}
```

Compiler output:
```text
error[E0499]: cannot borrow `s` as mutable more than once at a time
 --> main.rs:4:14
  |
3 |     let r1 = &mut s;
  |              ------ first mutable borrow occurs here
4 |     let r2 = &mut s;
  |              ^^^^^^ second mutable borrow occurs here
5 |     println!("{} {}", r1, r2);
  |                       -- first borrow later used here
```

**Plain-English translation:** Both `r1` and `r2` try to hold write-access to `s` at the same time (line 5 uses both). If `r1` resized the `String` while `r2` held a pointer to it, `r2` would dangle.

**Fix:** Finish using `r1` (or put it in its own inner `{ ... }` scope) before creating `r2`:

```rust
fn main() {
    let mut s = String::from("alert");
    {
        let r1 = &mut s;
        r1.push_str(":cpu");
    } // r1's borrow ends here
    let r2 = &mut s;
    r2.push_str(":high");
    println!("{}", s);
}
```

**Exact output:**
```text
alert:cpu:high
```

**Trace:**
1. Inside the inner `{ ... }` block, `r1` exclusively borrows `s` and appends `":cpu"`.
2. At `}`, `r1` ends, releasing the mutable borrow.
3. `r2` now safely takes a fresh mutable borrow and appends `":high"`.
4. `r2` is no longer used after line 8 (NLL), so `println!("{}", s)` can read `s` cleanly.

<!-- page -->

## Mixing Shared and Mutable Borrows

You also cannot hold a shared `&s` and then take `&mut s` while the shared borrow is still going to be used later (`error[E0502]`).

> **Watch out:** Two mutable borrows at once (`E0499`) or a mutable borrow while a shared borrow is still live (`E0502`) are the most common borrow-checker errors. Fix them by finishing all reads before mutating, separating borrows into non-overlapping scopes, or passing a single `&mut` sequentially (a temporary re-borrow).

<!-- page -->

## Key Points

- Mutable borrowing requires both `let mut owner` and `&mut owner`.
- Aliasing XOR mutability: either many `&T` OR one `&mut T` at a time, never both active together.
- A borrow ends at its last use (NLL), or when its enclosing `{ ... }` scope closes.
- Fix `E0499` (two `&mut`) by finishing the first borrow before starting the second.

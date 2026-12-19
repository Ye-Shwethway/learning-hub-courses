# Slices and `String` vs `&str`

A **slice** is a borrowed view into a contiguous portion of a collection without owning it:
- `&[T]` borrows part (or all) of an array or `Vec<T>`.
- `&str` (string slice) borrows UTF-8 bytes from a `String` or from a string literal compiled into the binary.

Understanding **`String` vs `&str`** is essential:
- `String` is an **owned**, growable, heap-allocated UTF-8 buffer.
- `&str` is a **borrowed**, read-only view (pointer + byte length).

Prefer `&str` over `&String` for function parameters! Because Rust automatically coerces `&String` to `&str` (*deref coercion*), a function taking `&str` accepts **both** `&String` and string literals `"hello"`.

## Worked Example: Slices and Compiler Error (`E0502`)

First, see how a slice borrows its source and prevents a stale pointer bug:

```rust
// COMPILE ERROR — mutating String while a &str slice borrows it
fn main() {
    let mut s = String::from("hello world");
    let first = &s[0..5];
    s.clear();
    println!("{}", first);
}
```

Compiler output:
```text
error[E0502]: cannot borrow `s` as mutable because it is also borrowed as immutable
 --> main.rs:4:5
  |
3 |     let first = &s[0..5];
  |                  - immutable borrow occurs here
4 |     s.clear();
  |     ^^^^^^^^^ mutable borrow occurs here
5 |     println!("{}", first);
  |                    ----- immutable borrow later used here
```

**Plain-English translation:** `first` points into `s`'s bytes (`"hello"`). If `s.clear()` emptied the buffer while `first` was still needed on line 5, `first` would point to garbage. **Fix:** finish using `first` before calling `s.clear()`.

```rust
fn first_word(s: &str) -> &str {
    match s.find(' ') {
        Some(idx) => &s[..idx],
        None => s,
    }
}

fn main() {
    let owned = String::from("rust slices");
    let nums = [10, 20, 30, 40];
    let middle: &[i32] = &nums[1..3];
    println!("word={} middle={:?}", first_word(&owned), middle);
    println!("lit={}", first_word("single"));
}
```

**Exact output:**
```text
word=rust middle=[20, 30]
lit=single
```

**Trace:**
1. `first_word(&owned)` coerces `&String` to `&str`, finds `' '` at byte index `4`, and returns `&s[..4]` (`"rust"`).
2. `&nums[1..3]` creates a slice `&[i32]` viewing elements at indices `1` and `2` (`[20, 30]`) with zero copying.
3. `first_word("single")` works on a string literal directly because the parameter is `&str`.

<!-- page -->

## `String` vs `&str` Trap

> **Watch out:** Confusing `String` and `&str` triggers `error[E0308]: expected &str, found String` (or vice versa). Convert `&str` to `String` with `.to_string()` or `String::from(s)`; borrow a `String` as `&str` with `&s` or `s.as_str()`. Also remember you cannot index a `String` by integer (`s[0]`) because UTF-8 characters can be 1 to 4 bytes wide — use `.chars()` or byte slices on valid boundaries.

<!-- page -->

## Key Points

- `String` owns heap UTF-8 memory; `&str` borrows a read-only view of UTF-8 bytes.
- Accept `&str` (not `&String`) and `&[T]` (not `&Vec<T>`) in read-only function parameters.
- Slices are borrows: the borrow checker prevents clearing or mutating the owner while a slice is still in use.

# `impl` Blocks and Methods

Methods attach behavior to a struct inside an `impl StructName { ... }` block. A method's first parameter is always a form of `self`, which directly expresses its ownership contract:

- `&self` — borrows the struct read-only (most common).
- `&mut self` — borrows the struct mutably to update its fields.
- `self` — **takes ownership** and consumes the struct (used for final transformations).

When you call `rect.area()`, Rust automatically borrows `rect` as `&rect` or `&mut rect` to match the method signature (*automatic referencing*).

## Worked Example: Read-Only and Mutating Methods

```rust
struct Rectangle {
    width: u32,
    height: u32,
}

impl Rectangle {
    fn area(&self) -> u32 {
        self.width * self.height
    }

    fn scale(&mut self, factor: u32) {
        self.width *= factor;
        self.height *= factor;
    }

    fn can_hold(&self, other: &Rectangle) -> bool {
        self.width >= other.width && self.height >= other.height
    }
}

fn main() {
    let mut r = Rectangle { width: 4, height: 3 };
    let small = Rectangle { width: 3, height: 2 };
    println!("initial_area={} holds={}", r.area(), r.can_hold(&small));
    r.scale(2);
    println!("scaled_area={}", r.area());
}
```

**Exact output:**
```text
initial_area=12 holds=true
scaled_area=48
```

**Trace:**
1. `r.area()` borrows `&r`, multiplies `4 * 3`, and returns `12`.
2. `r.can_hold(&small)` borrows both `&r` and `&small`, checking `4 >= 3 && 3 >= 2` -> `true`.
3. `r.scale(2)` mutably borrows `&mut r`, doubling `width` to `8` and `height` to `6`.
4. `r.area()` now computes `8 * 6 = 48`.

<!-- page -->

## Accidentally Consuming `self`

> **Watch out:** Writing `fn area(self) -> u32` (by value) instead of `fn area(&self) -> u32` moves the struct into `area()` and drops it at the end of the call! Calling `r.area()` a second time will then fail with `error[E0382]: use of moved value: r`. Always default to `&self` unless you explicitly intend to mutate (`&mut self`) or consume (`self`).

<!-- page -->

## Key Points

- Methods live in `impl TypeName { ... }` blocks and take `&self`, `&mut self`, or `self` as their first parameter.
- Default to `&self` for read-only methods and `&mut self` for in-place mutations; reserve `self` for consuming transforms.
- Calling `x.method()` automatically applies `&` or `&mut` to match the method's `self` receiver.

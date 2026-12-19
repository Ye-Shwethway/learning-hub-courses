# Enums and `Option<T>`

A Rust **`enum`** represents a value that can be **one of several variants** — and unlike C-style enums, each variant can carry its own typed data!

Rust intentionally has **no `null`**. Instead, the standard library defines:
```rust
enum Option<T> {
    Some(T),
    None,
}
```
Because `Option<i32>` and `i32` are completely different types, the compiler forces you to handle the `None` case before you can use the inner `T` — eliminating null-pointer crashes at compile time.

## Worked Example: Custom Enum and `Option<T>`

```rust
enum Packet {
    Ping,
    Data(String),
    Error { code: u16, msg: String },
}

fn describe(p: &Packet) -> String {
    match p {
        Packet::Ping => String::from("ping"),
        Packet::Data(body) => format!("data:{}", body),
        Packet::Error { code, msg } => format!("err({}):{}", code, msg),
    }
}

fn find_first_even(nums: &[i32]) -> Option<i32> {
    for &n in nums {
        if n % 2 == 0 {
            return Some(n);
        }
    }
    None
}

fn main() {
    let p = Packet::Error { code: 502, msg: String::from("bad gateway") };
    println!("{}", describe(&p));
    let found = find_first_even(&[1, 3, 8, 9]).unwrap_or(-1);
    let missing = find_first_even(&[1, 3, 5]).unwrap_or(-1);
    println!("found={} missing={}", found, missing);
}
```

**Exact output:**
```text
err(502):bad gateway
found=8 missing=-1
```

**Trace:**
1. `Packet` holds three different shapes: unit (`Ping`), tuple (`Data(String)`), and struct-like (`Error { code, msg }`).
2. `find_first_even(&[1, 3, 8, 9])` returns `Some(8)`; `.unwrap_or(-1)` extracts `8`.
3. `find_first_even(&[1, 3, 5])` returns `None`; `.unwrap_or(-1)` safely falls back to `-1`.

<!-- page -->

## Do Not Abuse `.unwrap()` on `Option`

> **Watch out:** Calling `.unwrap()` on a `None` value panics and crashes your program at runtime — throwing away the exact safety `Option<T>` gave you! Use `match`, `.unwrap_or(default)`, or `if let` whenever `None` is a normal, expected possibility.

<!-- page -->

## Key Points

- Rust enums are algebraic sum types: each variant can carry unit, tuple, or named-field payloads.
- Rust has no `null`; absence is explicitly modeled by `Option<T>` (`Some(T)` or `None`).
- Prefer `match` or `.unwrap_or(...)` over `.unwrap()` so `None` is handled safely.

# Structs and Construction

A **`struct`** groups related named fields into a single custom type. Unlike classes in Dart or Python, a Rust struct holds **only data** — its behavior lives in separate `impl` blocks (next lesson).

Rust also provides:
- **Field init shorthand:** when a local variable has the same name as a field, write `name` instead of `name: name`.
- **Struct update syntax (`..base`):** build a new struct by overriding a few fields and taking the rest from `base`.
- **Tuple structs** (`struct Port(u16);`) for lightweight named wrappers, and `#[derive(Debug)]` so `{:?}` can print the struct.

## Worked Example: Building and Updating Structs

```rust
#[derive(Debug)]
struct Server {
    host: String,
    port: u16,
    active: bool,
}

fn make_server(host: String, port: u16) -> Server {
    Server { host, port, active: true }
}

fn main() {
    let primary = make_server(String::from("10.0.0.10"), 443);
    let backup = Server {
        host: String::from("10.0.0.11"),
        ..primary
    };
    println!("primary={:?}", primary);
    println!("backup={:?}", backup);
}
```

**Exact output:**
```text
primary=Server { host: "10.0.0.10", port: 443, active: true }
backup=Server { host: "10.0.0.11", port: 443, active: true }
```

**Trace:**
1. `make_server` uses field init shorthand for `host` and `port`, setting `active: true`.
2. `backup` provides a new `host` (`String`) and copies `port` (`u16`) and `active` (`bool`) from `primary` via `..primary`.
3. Because `port` and `active` are `Copy` types, `primary` remains completely usable on the next line!

<!-- page -->

## Ownership and Struct Update Syntax

What if `backup` had NOT replaced `host` and instead relied on `..primary` to pull `primary.host` (a `String`)? That would **move** `primary.host` into `backup`, partially moving `primary` so `println!("{:?}", primary)` would fail with `E0382`!

> **Watch out:** Struct update syntax (`..other`) uses move semantics for non-`Copy` fields like `String` or `Vec`. If `..other` pulls a `String` field from `other`, you can no longer use `other` as a whole afterwards. Also remember mutability in Rust applies to the **entire** struct binding (`let mut s = ...;`) — you cannot mark individual fields `mut`.

<!-- page -->

## Key Points

- `struct Name { field: Type, ... }` defines a named product type; add `#[derive(Debug)]` to print with `{:?}`.
- Field init shorthand avoids repeating `x: x` when variable and field names match.
- Mutability is all-or-nothing on the binding (`let mut s`), never per field.
- Struct update syntax (`..other`) copies `Copy` fields and **moves** owned heap fields.

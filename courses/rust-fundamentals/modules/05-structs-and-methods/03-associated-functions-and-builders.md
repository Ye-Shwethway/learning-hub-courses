# Associated Functions and Builders

Functions inside an `impl` block that do **not** take `self` are called **associated functions**. You call them on the type itself with `::` — for example `String::from("hi")` or `Config::new("prod")`.

Inside an `impl` block, `Self` is an alias for the struct's own type name. By combining a `new` associated function with consuming `mut self -> Self` setter methods, you get Rust's clean **builder pattern** without needing optional parameters or overloaded constructors.

## Worked Example: `new()` and Builder Chaining

```rust
#[derive(Debug)]
struct RequestConfig {
    host: String,
    port: u16,
    tls: bool,
}

impl RequestConfig {
    fn new(host: &str) -> Self {
        Self {
            host: host.to_string(),
            port: 80,
            tls: false,
        }
    }

    fn with_port(mut self, port: u16) -> Self {
        self.port = port;
        self
    }

    fn with_tls(mut self) -> Self {
        self.tls = true;
        self
    }
}

fn main() {
    let cfg = RequestConfig::new("api.clinic.local")
        .with_port(443)
        .with_tls();
    println!("{:?}", cfg);
}
```

**Exact output:**
```text
RequestConfig { host: "api.clinic.local", port: 443, tls: true }
```

**Trace:**
1. `RequestConfig::new("api.clinic.local")` creates a default config (`port: 80, tls: false`).
2. `.with_port(443)` takes ownership of `self`, sets `port = 443`, and returns `self`.
3. `.with_tls()` takes ownership of that updated struct, sets `tls = true`, and returns the final `RequestConfig` to `cfg`.

<!-- page -->

## `::` vs `.` Syntax

> **Watch out:** Associated functions (no `self`) are called with `Type::func(...)`, whereas methods (taking `self`/`&self`/`&mut self`) are called with `value.method(...)`. Writing `cfg.new("x")` fails because `new` has no `self` parameter; writing `RequestConfig::with_tls()` without an instance also fails because `with_tls` expects a `Self` receiver.

<!-- page -->

## Key Points

- Associated functions live in `impl` without a `self` parameter and are called via `Type::name(...)`.
- `Self` inside `impl` refers to the implementing type, keeping constructors DRY.
- Consuming `mut self -> Self` methods enable ergonomic, zero-cost builder chains.

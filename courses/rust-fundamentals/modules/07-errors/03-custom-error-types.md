# Custom Error Types

Returning `Result<T, String>` works for quick scripts, but callers cannot easily match on string messages. In real Rust code, you define a **custom error `enum`** so callers can handle each failure mode exhaustively with `match`.

Implementing `std::fmt::Display` on your error enum gives every variant a clean human-readable message, and `.map_err(...)` converts lower-level errors (like `ParseIntError`) into your enum so `?` works smoothly.

## Worked Example: A Custom `ConfigError` Enum

```rust
use std::fmt;

#[derive(Debug, PartialEq)]
enum ConfigError {
    MissingKey,
    BadNumber,
    OutOfRange(u16),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            ConfigError::MissingKey => write!(f, "missing key=value separator"),
            ConfigError::BadNumber => write!(f, "value is not a valid u16"),
            ConfigError::OutOfRange(v) => write!(f, "port {} is out of range", v),
        }
    }
}

fn parse_port_line(line: &str) -> Result<u16, ConfigError> {
    let (_, val) = line.split_once('=').ok_or(ConfigError::MissingKey)?;
    let port: u16 = val.trim().parse().map_err(|_| ConfigError::BadNumber)?;
    if port < 1024 {
        return Err(ConfigError::OutOfRange(port));
    }
    Ok(port)
}

fn main() {
    for sample in ["port=8080", "port=80", "port=abc", "broken"] {
        match parse_port_line(sample) {
            Ok(p) => println!("{} -> Ok({})", sample, p),
            Err(e) => println!("{} -> Err: {}", sample, e),
        }
    }
}
```

**Exact output:**
```text
port=8080 -> Ok(8080)
port=80 -> Err: port 80 is out of range
port=abc -> Err: value is not a valid u16
broken -> Err: missing key=value separator
```

**Trace:**
1. `line.split_once('=')` returns `Option<(&str, &str)>`; `.ok_or(ConfigError::MissingKey)?` turns `None` into `Err(ConfigError::MissingKey)`.
2. `val.trim().parse().map_err(|_| ConfigError::BadNumber)?` maps any `ParseIntError` into `ConfigError::BadNumber`.
3. Ports below `1024` return `Err(ConfigError::OutOfRange(port))`; `println!("{}", e)` formats each error cleanly using `Display`.

<!-- page -->

## Error Conversion with `?`

> **Watch out:** If your function returns `Result<T, MyError>` and you apply `?` to a `Result<U, ParseIntError>` without converting it (via `.map_err(...)` or `impl From<ParseIntError> for MyError`), `rustc` fails with `error[E0277]: '?' couldn't convert the error to MyError`. Always map inner errors explicitly or implement `From`.

<!-- page -->

## Key Points

- Model domain failures with a custom `enum` (`#[derive(Debug, PartialEq)]`) instead of raw `String`s.
- Implement `std::fmt::Display` for clean, human-readable error messages.
- Use `.ok_or(...)` (for `Option`) and `.map_err(...)` (for `Result`) to convert inner failures into your custom error type before `?`.

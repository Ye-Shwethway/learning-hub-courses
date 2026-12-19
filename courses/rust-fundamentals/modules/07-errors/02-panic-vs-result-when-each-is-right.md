# `panic!` vs `Result`: When Each Is Right

Rust separates failures into two distinct categories:
- **Recoverable errors (`Result<T, E>`):** bad user input, missing files, invalid network packets, parse failures. The caller can retry, log, or show a friendly message.
- **Unrecoverable bugs (`panic!`):** broken internal invariants that should be impossible if the code is right (e.g. out-of-bounds array index). A panic unwinds and terminates the thread/program.

Default to **`Result`**. Reach for `panic!` (or `.expect("reason")`) only in tests, prototypes, or when you have already mathematically proven the value cannot fail (like parsing a hardcoded constant `"127.0.0.1"`).

## Worked Example: Turning an `.unwrap()` Crash into Safe `Result` Handling

```rust
fn parse_timeout_ms(raw: &str) -> Result<u64, String> {
    let ms: u64 = raw.trim().parse().map_err(|_| format!("not a number: {}", raw))?;
    if ms == 0 || ms > 60_000 {
        return Err(format!("out of range (1..=60000): {}", ms));
    }
    Ok(ms)
}

fn main() {
    for input in ["500", "0", "fast"] {
        match parse_timeout_ms(input) {
            Ok(ms) => println!("{} -> ok ({}ms)", input, ms),
            Err(e) => println!("{} -> err ({})", input, e),
        }
    }
}
```

**Exact output:**
```text
500 -> ok (500ms)
0 -> err (out of range (1..=60000): 0)
fast -> err (not a number: fast)
```

**Trace:**
1. `"500"` parses cleanly and lies in `1..=60_000`, yielding `Ok(500)`.
2. `"0"` parses as `0`, triggers the range guard, and returns a descriptive `Err(...)` instead of crashing.
3. `"fast"` fails `.parse()` and returns `Err("not a number: fast")`. The program keeps running through every input!

<!-- page -->

## Breaking the `.unwrap()` Habit

> **Watch out:** Using `.unwrap()` on untrusted input is a **panic habit** that crashes production servers on the first malformed request! If you genuinely have a proven invariant (like `let port: u16 = "443".parse().expect("hardcoded valid port");`), use `.expect("why this cannot fail")` instead of bare `.unwrap()` so any future surprise leaves a clear message.

<!-- page -->

## Key Points

- Use `Result` for every failure a caller might reasonably encounter (input, I/O, parsing).
- Reserve `panic!` for broken internal invariants and tests.
- Never `.unwrap()` external input; prefer `?`, `match`, `.unwrap_or(...)`, or `.expect("proven invariant")` when truly impossible to fail.

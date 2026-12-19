# Plan a Small CLI Tool

In this 3-lesson capstone, you will design, build, and review a small Rust CLI log-analyzer tool — modeled directly on the `minigrep` architecture from *The Rust Programming Language*.

A clean Rust CLI separates two layers:
1. **Argument parsing (`CliConfig::parse(args: &[&str]) -> Result<CliConfig, CliError>`):** validates flags and positional inputs without touching the OS directly, making it 100% unit-testable.
2. **Domain logic:** pure functions over `&str` slices returning `Result` and structured structs/enums.

## Worked Example: Parsing CLI Arguments into a Typed `CliConfig`

```rust
#[derive(Debug, PartialEq)]
enum Level {
    Info,
    Warn,
    Error,
}

#[derive(Debug, PartialEq)]
struct CliConfig {
    min_level: Level,
    query: String,
}

fn parse_args(args: &[&str]) -> Result<CliConfig, String> {
    if args.len() < 2 {
        return Err(String::from("usage: logtool <info|warn|error> <query>"));
    }
    let min_level = match args[0] {
        "info" => Level::Info,
        "warn" => Level::Warn,
        "error" => Level::Error,
        other => return Err(format!("unknown level: {}", other)),
    };
    Ok(CliConfig { min_level, query: args[1].to_string() })
}

fn main() {
    println!("ok={:?}", parse_args(&["warn", "timeout"]));
    println!("err={:?}", parse_args(&["fatal", "timeout"]));
}
```

**Exact output:**
```text
ok=Ok(CliConfig { min_level: Warn, query: "timeout" })
err=Err("unknown level: fatal")
```

**Trace:**
1. `parse_args(&["warn", "timeout"])` checks length (`2 >= 2`), matches `"warn"` -> `Level::Warn`, and returns `Ok(CliConfig { ... })`.
2. `parse_args(&["fatal", "timeout"])` hits the fallback arm `other` and returns a clear `Err("unknown level: fatal")` instead of panicking.

<!-- page -->

## Keep Logic Out of `main()`

> **Watch out:** Putting `std::env::args()` and `println!` directly inside every helper function makes your CLI almost impossible to test. Keep `main()` thin — read OS args once, pass `&[&str]` into pure functions that return `Result`, and print the final output at the boundary.

<!-- page -->

## Key Points

- Design CLI tools as thin I/O shells around pure, testable functions taking `&[&str]` and `&str`.
- Represent valid states (like `Level`) with enums so invalid values are rejected once at the boundary.
- Return `Result<CliConfig, E>` from argument parsing so usage errors are reported cleanly without panicking.

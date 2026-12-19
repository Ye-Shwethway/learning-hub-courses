# Build It: Parsing and Filtering Logs

Now we assemble the core engine of our log analyzer using everything you have learned:
- Borrowed `&str` slices for zero-copy line parsing (`LogEntry<'a>`).
- `Result` + `?` for malformed line detection.
- Iterator pipelines (`.lines()`, `.filter()`, `.collect()`) to select matching entries.

Each log line follows the format `LEVEL|SERVICE|MESSAGE`, such as `ERROR|auth|invalid token`.

## Worked Example: Zero-Copy Log Parser and Filter

```rust
#[derive(Debug, PartialEq)]
struct LogEntry<'a> {
    level: &'a str,
    service: &'a str,
    message: &'a str,
}

fn parse_line(line: &str) -> Result<LogEntry<'_>, String> {
    let mut parts = line.trim().splitn(3, '|');
    let level = parts.next().filter(|s| !s.is_empty()).ok_or("missing level")?;
    let service = parts.next().filter(|s| !s.is_empty()).ok_or("missing service")?;
    let message = parts.next().ok_or("missing message")?;
    Ok(LogEntry { level, service, message })
}

fn main() {
    let raw = "INFO|web|started
ERROR|db|disk full
";
    let entries: Vec<LogEntry> = raw
        .lines()
        .filter_map(|l| parse_line(l).ok())
        .filter(|e| e.level == "ERROR")
        .collect();
    println!("errors={:?}", entries);
}
```

**Exact output:**
```text
errors=[LogEntry { level: "ERROR", service: "db", message: "disk full" }]
```

**Trace:**
1. `LogEntry<'a>` borrows slices straight out of `raw` — zero heap allocations per log line!
2. `splitn(3, '|')` splits on at most 2 `'|'` delimiters, so any `'|'` inside `message` stays intact.
3. `.lines()` handles both 
 and Windows 
 automatically; `.filter_map(|l| parse_line(l).ok())` keeps valid entries and `.filter(|e| e.level == "ERROR")` selects only errors.

<!-- page -->

## Line Endings and Blank Lines

> **Watch out:** Splitting text manually with `.split('
')` leaves trailing `` characters on Windows files and produces a trailing empty `""` after a final newline. Always use `.lines()`, which strips both `
` and `
` cleanly, and skip blank lines (`l.trim().is_empty()`) before parsing.

<!-- page -->

## Key Points

- `struct LogEntry<'a>` with `&'a str` fields parses log lines with zero per-line `String` allocations.
- `splitn(3, '|')` preserves delimiters that appear inside the final message field.
- Use `.lines()` instead of `.split('
')` so Windows `
` and Linux `
` behave identically.

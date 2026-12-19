# Review and Report

The final step of any engineering tool is producing a **deterministic, human-readable report** and reviewing your design for safety and clarity:
- Zero `.unwrap()` calls on external input.
- Borrowed `&str` inputs where ownership isn't needed.
- Deterministic output ordering (sorted keys or explicit struct fields, never raw `HashMap` iteration order).

## Worked Example: Deterministic Service Summary Report

```rust
use std::collections::HashMap;

fn summarize_services(raw: &str) -> String {
    let mut counts: HashMap<&str, usize> = HashMap::new();
    let mut malformed = 0usize;

    for line in raw.lines().filter(|l| !l.trim().is_empty()) {
        let mut parts = line.splitn(3, '|');
        match (parts.next(), parts.next(), parts.next()) {
            (Some(_), Some(svc), Some(_)) if !svc.is_empty() => {
                *counts.entry(svc).or_insert(0) += 1;
            }
            _ => malformed += 1,
        }
    }

    let mut pairs: Vec<(&str, usize)> = counts.into_iter().collect();
    pairs.sort_by_key(|&(svc, _)| svc);

    let mut out = Vec::new();
    for (svc, n) in pairs {
        out.push(format!("{}: {}", svc, n));
    }
    out.push(format!("malformed: {}", malformed));
    out.join("
")
}

fn main() {
    let sample = "INFO|web|ok
ERROR|db|fail
WARN|web|slow
badline
";
    println!("{}", summarize_services(sample));
}
```

**Exact output:**
```text
db: 1
web: 2
malformed: 1
```

**Trace:**
1. Valid lines increment their service count in `counts`; `"badline"` fails the 3-part match and increments `malformed` to `1`.
2. `counts.into_iter().collect()` moves the pairs into a `Vec` and `pairs.sort_by_key(|&(svc, _)| svc)` sorts alphabetically (`"db"` before `"web"`).
3. `out.join("
")` produces a clean, 100% deterministic multi-line report.

<!-- page -->

## `HashMap` Iteration Order Is Randomized

> **Watch out:** Rust's `HashMap` intentionally randomizes its hash seed on every run to defend against HashDoS attacks. Printing a `HashMap` directly without sorting its keys (or using `std::collections::BTreeMap`) produces output in unpredictable order and causes flaky tests!

<!-- page -->

## Key Points

- Always sort `HashMap` entries (or use `BTreeMap`) before generating reports or comparing output in tests.
- Count and report malformed lines explicitly rather than panicking or silently hiding data quality issues.
- You have completed Rust Fundamentals: ownership, borrowing, slices, lifetimes, structs, enums, `Option`/`Result`, collections, iterators, closures, generics, and traits!

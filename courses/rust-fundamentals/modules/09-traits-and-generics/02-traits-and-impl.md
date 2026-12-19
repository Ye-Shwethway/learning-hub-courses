# Traits and `impl`

A **trait** defines shared behavior that different types can implement — similar to an interface in Dart or TypeScript, but without inheritance hierarchies.

Traits can include:
- **Required methods** (signatures ending with `;`) that every implementing type must provide.
- **Default methods** (with a body) that types inherit automatically or can override.

You can accept any type implementing a trait using concise `impl Trait` parameter syntax (`fn print_summary(item: &impl Summarize)`).

## Worked Example: Defining and Implementing a `Summarize` Trait

```rust
trait Summarize {
    fn title(&self) -> &str;

    fn summary(&self) -> String {
        format!("[Summary] {}", self.title())
    }
}

struct Alert {
    service: String,
    severity: String,
}

impl Summarize for Alert {
    fn title(&self) -> &str {
        &self.service
    }

    fn summary(&self) -> String {
        format!("[{}] {}", self.severity, self.service)
    }
}

struct Note {
    heading: String,
}

impl Summarize for Note {
    fn title(&self) -> &str {
        &self.heading
    }
}

fn format_line(item: &impl Summarize) -> String {
    item.summary()
}

fn main() {
    let a = Alert { service: String::from("db-01"), severity: String::from("CRIT") };
    let n = Note { heading: String::from("Shift handover") };
    println!("{}", format_line(&a));
    println!("{}", format_line(&n));
}
```

**Exact output:**
```text
[CRIT] db-01
[Summary] Shift handover
```

**Trace:**
1. `Alert` implements `title` and overrides `summary`, producing `"[CRIT] db-01"`.
2. `Note` implements only `title`, automatically inheriting the default `summary` method (`"[Summary] Shift handover"`).
3. `format_line(&impl Summarize)` accepts both types seamlessly via static dispatch.

<!-- page -->

## The Orphan Rule

> **Watch out:** Rust enforces the **orphan rule**: you may implement a trait `T` for a type `S` only if **either `T` or `S` is defined in your own crate**. You cannot write `impl std::fmt::Display for Vec<i32>` because both `Display` and `Vec` belong to the standard library (otherwise two crates could define conflicting implementations). If you need to format a foreign type, wrap it in a local tuple struct (`struct MyList(Vec<i32>);`).

<!-- page -->

## Key Points

- `trait Name { ... }` defines a shared contract; `impl Name for Type { ... }` fulfills it.
- Default trait methods reduce boilerplate and can be overridden per type.
- `item: &impl MyTrait` is clean syntax for a bounded generic parameter.
- The orphan rule requires either the trait or the type to be local to your crate.

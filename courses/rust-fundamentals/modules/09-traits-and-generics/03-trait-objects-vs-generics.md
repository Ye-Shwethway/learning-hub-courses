# Trait Objects vs Generics

Generics (`<T: Trait>`) use **static dispatch**: every element in a `Vec<T>` must have the **exact same** concrete type `T`, chosen at compile time.

What if you need a single `Vec` that holds **different** concrete types implementing the same trait — for example, a list of heterogeneous UI widgets or health checks (`PingCheck`, `DiskCheck`)?

That is what **trait objects** (`&dyn Trait` or `Box<dyn Trait>`) solve. A trait object stores a pointer to the data plus a **vtable** pointer for **dynamic dispatch** at runtime.

## Worked Example: Heterogeneous `Vec<Box<dyn HealthCheck>>`

```rust
trait HealthCheck {
    fn status(&self) -> String;
}

struct PingCheck { host: String }
impl HealthCheck for PingCheck {
    fn status(&self) -> String { format!("ping:{}=ok", self.host) }
}

struct DiskCheck { free_gb: u32 }
impl HealthCheck for DiskCheck {
    fn status(&self) -> String { format!("disk:{}GB", self.free_gb) }
}

fn run_all(checks: &[Box<dyn HealthCheck>]) -> Vec<String> {
    checks.iter().map(|c| c.status()).collect()
}

fn main() {
    let checks: Vec<Box<dyn HealthCheck>> = vec![
        Box::new(PingCheck { host: String::from("10.0.0.1") }),
        Box::new(DiskCheck { free_gb: 120 }),
    ];
    for line in run_all(&checks) {
        println!("{}", line);
    }
}
```

**Exact output:**
```text
ping:10.0.0.1=ok
disk:120GB
```

**Trace:**
1. `PingCheck` and `DiskCheck` are two different structs with different sizes, yet both implement `HealthCheck`.
2. Wrapping each in `Box::new(...)` gives them the uniform type `Box<dyn HealthCheck>`, so both fit inside one `Vec`.
3. `run_all` calls `c.status()` through each object's vtable, printing both results cleanly.

<!-- page -->

## Generics vs `dyn Trait` vs `enum`

> **Watch out:** A generic `Vec<T>` where `T: HealthCheck` **cannot** hold both a `PingCheck` and a `DiskCheck` at the same time — `T` resolves to one concrete type per `Vec`. Use generics for maximum speed with one type, an `enum` when the set of variants is fixed and closed, and `Box<dyn Trait>` when you need an open-ended heterogeneous collection.

<!-- page -->

## Key Points

- Generics (`<T: Trait>`) use static dispatch (zero overhead, one concrete type per collection).
- Trait objects (`&dyn Trait`, `Box<dyn Trait>`) use dynamic dispatch via a vtable, enabling heterogeneous collections.
- Prefer generics or an `enum` when the set of types is fixed; use `dyn Trait` for extensible polymorphism.

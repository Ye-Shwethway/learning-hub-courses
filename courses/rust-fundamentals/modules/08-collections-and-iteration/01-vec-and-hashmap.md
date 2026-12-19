# `Vec<T>` and `HashMap<K, V>`

Unlike fixed-size arrays (`[i32; 4]`), Rust's two workhorse heap collections grow dynamically:
- **`Vec<T>`:** a contiguous growable list (`vec![1, 2, 3]`, `.push()`, `.pop()`, `.get(i)`).
- **`HashMap<K, V>`** (from `std::collections::HashMap`): a hash table mapping keys to values (`.insert(k, v)`, `.get(&k)`, and the ergonomic `.entry(k).or_insert(default)` API).

## Worked Example: Word Frequency Counter with `Vec` and `HashMap`

```rust
use std::collections::HashMap;

fn main() {
    let words = vec!["rust", "safe", "rust", "fast", "rust"];
    let mut counts: HashMap<&str, usize> = HashMap::new();

    for w in &words {
        let entry = counts.entry(w).or_insert(0);
        *entry += 1;
    }

    println!("rust={} safe={} missing={:?}",
        counts.get("rust").copied().unwrap_or(0),
        counts.get("safe").copied().unwrap_or(0),
        counts.get("java"),
    );
}
```

**Exact output:**
```text
rust=3 safe=1 missing=None
```

**Trace:**
1. `words` is a `Vec<&str>` with 5 elements; `counts` starts as an empty `HashMap<&str, usize>`.
2. On the first `"rust"`, `counts.entry("rust").or_insert(0)` inserts `0` and returns `&mut 0`; `*entry += 1` increments it to `1`.
3. On the second and third `"rust"`, `.entry("rust").or_insert(0)` returns a mutable reference to the existing value, incrementing it to `2`, then `3`.
4. `.get("java")` safely returns `None` instead of crashing.

<!-- page -->

## Indexing Panics and Ownership Moves in `HashMap`

> **Watch out:** Indexing a vector (`v[99]`) or map (`counts["java"]`) **panics** if the index or key does not exist — always prefer `.get(...)` when the key might be absent. Also note that `map.insert(owned_string, 1)` **moves** `owned_string` into the `HashMap` (because `String` is not `Copy`), so you cannot use `owned_string` afterwards unless you borrow or clone it.

<!-- page -->

## Key Points

- `Vec<T>` stores a growable contiguous sequence on the heap; `HashMap<K, V>` stores key-value pairs.
- Use `.get(i)` / `.get(&k)` for safe `Option` lookups instead of panicking `[]` indexing.
- `map.entry(k).or_insert(default)` updates or inserts in a single hash lookup.
- Inserting owned `String` keys or values into a `HashMap` moves ownership into the map.

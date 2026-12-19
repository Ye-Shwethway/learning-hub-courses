# Maps

Go's built-in hash table is `map[K]V`. Create an empty usable map with `make(map[string]int)` or a literal `map[string]int{}`.

Key map idioms:
- **Zero-value lookup:** reading a missing key returns the value type's zero value (`0` for `int`, `""` for `string`), which makes frequency counters trivial (`counts[word]++`).
- **Comma-ok idiom:** distinguish a missing key from a stored zero value using `v, ok := m[k]`.
- **Delete:** `delete(m, k)` removes `k` safely (no-op if missing).

## Worked Example: Frequency Counter with Deterministic Sorted Output

```go
package main

import (
	"fmt"
	"sort"
)

func main() {
	words := []string{"go", "net", "go", "tls", "go"}
	counts := make(map[string]int)
	for _, w := range words {
		counts[w]++
	}

	keys := make([]string, 0, len(counts))
	for k := range counts {
		keys = append(keys, k)
	}
	sort.Strings(keys)

	for _, k := range keys {
		fmt.Printf("%s=%d\n", k, counts[k])
	}
	_, exists := counts["rust"]
	fmt.Println("has rust:", exists)
}
```

**Exact output:**
```text
go=3
net=1
tls=1
has rust: false
```

**Trace:**
1. `counts := make(map[string]int)` allocates a writable map.
2. `counts[w]++` reads `0` on first sight and increments to `1`, then `2`, then `3` for `"go"`.
3. Because map iteration order is randomized, we collect `keys`, sort with `sort.Strings(keys)`, and print in guaranteed alphabetical order (`go`, `net`, `tls`).
4. `_, exists := counts["rust"]` returns `false` because `"rust"` is absent.

<!-- page -->

## Two Classic Map Traps: `nil` Map Writes and Random Order

```go
// PANIC: assignment to entry in nil map!
// var m map[string]int
// m["a"] = 1 // runtime panic!
```

> **Watch out:** First, **writing to a `nil` map panics at runtime** (`assignment to entry in nil map`). Reading from or calling `len()` on a `nil` map is safe, but you must initialize a map with `make(map[K]V)` or `map[K]V{}` before writing to it. Second, **never assume map iteration order**: Go intentionally randomizes `for k := range m` on every run. Always sort the keys (`sort.Strings`) when deterministic output matters.

<!-- page -->

## Key Points

- Initialize maps with `make(map[K]V)` or `map[K]V{}` before inserting — writing to a `nil` map panics.
- Use `v, ok := m[k]` to distinguish a missing key from a present zero value.
- Map iteration order is intentionally randomized; sort keys before formatting deterministic output.

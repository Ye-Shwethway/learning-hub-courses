# Sentinel Errors and `errors.Is` / `errors.As`

When callers need to react differently to specific error conditions (like "not found" vs "permission denied"), Go gives you two clean patterns:

1. **Sentinel errors** (`var ErrNotFound = errors.New("not found")`): package-level error values checked with **`errors.Is(err, ErrNotFound)`** (walks the whole `%w` chain!).
2. **Custom error types** (`type ValidationError struct { Field, Reason string }` implementing `Error() string`): structured errors extracted with **`errors.As(err, &ve)`**.

## Worked Example: `errors.Is` and `errors.As` Through Wrapped Errors

```go
package main

import (
	"errors"
	"fmt"
)

var ErrNotFound = errors.New("not found")

type RangeError struct {
	Field string
	Value int
}

func (e *RangeError) Error() string {
	return fmt.Sprintf("%s=%d out of range", e.Field, e.Value)
}

func findAndCheck(m map[string]int, key string) (int, error) {
	v, ok := m[key]
	if !ok {
		return 0, fmt.Errorf("lookup %q: %w", key, ErrNotFound)
	}
	if v < 0 {
		return 0, fmt.Errorf("check %q: %w", key, &RangeError{Field: key, Value: v})
	}
	return v, nil
}

func main() {
	m := map[string]int{"temp": -5}
	_, err1 := findAndCheck(m, "missing")
	_, err2 := findAndCheck(m, "temp")

	fmt.Println("is NotFound:", errors.Is(err1, ErrNotFound))
	var re *RangeError
	if errors.As(err2, &re) {
		fmt.Printf("as RangeError: field=%s val=%d\n", re.Field, re.Value)
	}
}
```

**Exact output:**
```text
is NotFound: true
as RangeError: field=temp val=-5
```

**Trace:**
1. `err1` wraps `ErrNotFound` with `%w`; `errors.Is(err1, ErrNotFound)` unwraps the chain and returns `true`.
2. `err2` wraps `*RangeError`; `errors.As(err2, &re)` finds the `*RangeError` in the chain and populates `re` so we can read `re.Field` and `re.Value`.

<!-- page -->

## Never Use `==` on Wrapped Errors

> **Watch out:** Comparing `err1 == ErrNotFound` returns **`false`** as soon as `ErrNotFound` is wrapped with `fmt.Errorf("...: %w", ErrNotFound)`! Always use `errors.Is(err, target)` for sentinel errors and `errors.As(err, &customErr)` for custom error types.

<!-- page -->

## Key Points

- Sentinel errors (`var ErrX = errors.New(...)`) name specific failure conditions; check them with `errors.Is`.
- Custom error types implement `Error() string` and carry structured fields; extract them with `errors.As`.
- Never use `err == ErrX` on errors that may be wrapped — use `errors.Is`.

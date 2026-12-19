# Creating and Wrapping Errors

When a low-level function fails (`strconv.Atoi` returns `invalid syntax`), returning that raw error straight to the user loses context: *which* field failed?

Go solves this with **error wrapping** using `fmt.Errorf("context: %w", err)`. The `%w` verb adds human-readable context **while preserving the original underlying error** inside a chain that callers can still unwrap with `errors.Unwrap`, `errors.Is`, and `errors.As`.

## Worked Example: Wrapping Context with `%w`

```go
package main

import (
	"errors"
	"fmt"
	"strconv"
)

func loadTimeout(raw string) (int, error) {
	v, err := strconv.Atoi(raw)
	if err != nil {
		return 0, fmt.Errorf("loadTimeout(%q): %w", raw, err)
	}
	return v, nil
}

func main() {
	_, err := loadTimeout("fast")
	fmt.Println("wrapped:", err)
	fmt.Println("unwrapped:", errors.Unwrap(err))
}
```

**Exact output:**
```text
wrapped: loadTimeout("fast"): strconv.Atoi: parsing "fast": invalid syntax
unwrapped: strconv.Atoi: parsing "fast": invalid syntax
```

**Trace:**
1. `strconv.Atoi("fast")` fails with a `*strconv.NumError`.
2. `fmt.Errorf("loadTimeout(%q): %w", raw, err)` prepends `"loadTimeout(\"fast\"): "` while keeping the original error attached via `%w`.
3. `errors.Unwrap(err)` retrieves the exact original `strconv.Atoi` error.

<!-- page -->

## `%w` vs `%v` in `fmt.Errorf`

> **Watch out:** Using `%v` instead of `%w` (`fmt.Errorf("load: %v", err)`) produces the exact same printed text, **but breaks the error chain**! `errors.Unwrap(err)` returns `nil` and `errors.Is` / `errors.As` will no longer match the original cause. Use `%w` whenever callers may need to inspect the root cause.

<!-- page -->

## Key Points

- Wrap errors with `fmt.Errorf("context: %w", err)` to add call-site context without losing the original error.
- `%v` formats the text only and discards the error chain; `%w` preserves it.
- Keep error messages lowercase with no trailing punctuation so wrapped chains read naturally (`a: b: c`).

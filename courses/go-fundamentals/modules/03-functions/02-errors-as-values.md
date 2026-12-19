# Errors as Values

Go has no `try`/`catch` exceptions. Instead, functions that can fail return an `error` as their **last return value** (`(T, error)`). A `nil` error means success; any non-`nil` error means failure.

Create errors with `errors.New("message")` or `fmt.Errorf("bad port: %d", p)`, and check `if err != nil` right at the call site so error handling stays visible and linear.

## Worked Example: Returning and Checking `(int, error)`

```go
package main

import (
	"errors"
	"fmt"
)

func safeDiv(a, b int) (int, error) {
	if b == 0 {
		return 0, errors.New("division by zero")
	}
	return a / b, nil
}

func main() {
	if q, err := safeDiv(10, 2); err != nil {
		fmt.Println("err:", err)
	} else {
		fmt.Println("10/2 =", q)
	}

	if _, err := safeDiv(10, 0); err != nil {
		fmt.Println("10/0 err:", err)
	}
}
```

**Exact output:**
```text
10/2 = 5
10/0 err: division by zero
```

**Trace:**
1. `safeDiv(10, 2)` sees `b != 0` and returns `(5, nil)`. `err == nil`, so the `else` branch prints `10/2 = 5`.
2. `safeDiv(10, 0)` returns `(0, errors.New("division by zero"))`. `err != nil` triggers, printing `10/0 err: division by zero`.

<!-- page -->

## Shadowed `err` Variables

```go
// BUG: inner `err :=` shadows the outer `err`!
// func load() (err error) {
//     if ok {
//         val, err := parse() // creates a NEW inner `err`!
//         _ = val
//         _ = err
//     }
//     return err // returns the OUTER `err` (still nil)!
// }
```

> **Watch out:** **Shadowing `err`** is a classic Go bug! Inside an `if` or `for` block, writing `x, err := ...` when `err` already exists in an outer scope creates a brand-new inner `err` that hides the outer one. Return errors explicitly inside the block (`if err != nil { return 0, err }`) or declare `var x T` beforehand and use `=` instead of `:=`.

<!-- page -->

## Key Points

- Idiomatic Go returns `(result, error)` with `nil` signaling success.
- Check `if err != nil` immediately after calling a fallible function.
- Avoid shadowing `err` inside nested blocks with `:=` — return `err` explicitly where it occurs.

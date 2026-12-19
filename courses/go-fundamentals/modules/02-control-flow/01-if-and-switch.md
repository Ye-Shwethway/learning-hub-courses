# `if` and `switch`

Go's `if` and `switch` omit parentheses around conditions and require `{ ... }` braces. Two Go-specific features make them remarkably clean:

1. **Short init statements:** `if n := len(s); n > 0 { ... }` scopes `n` tightly to the `if`/`else` chain.
2. **Clean `switch`:** cases do **not** fall through automatically (no `break` needed!), a single `case` can list multiple values (`case 200, 201:`), and a **tagless `switch { ... }`** replaces long `if / else if` ladders cleanly.

## Worked Example: Init `if` and Tagless `switch`

```go
package main

import "fmt"

func gradeTemp(c int) string {
	switch {
	case c < 36:
		return "low"
	case c <= 37:
		return "normal"
	default:
		return "fever"
	}
}

func main() {
	if msg := "ok"; len(msg) > 0 {
		fmt.Println("msg:", msg)
	}
	fmt.Println(gradeTemp(35), gradeTemp(37), gradeTemp(39))
}
```

**Exact output:**
```text
msg: ok
low normal fever
```

**Trace:**
1. `if msg := "ok"; len(msg) > 0` initializes `msg` only for the `if` block and prints `msg: ok`.
2. `gradeTemp` uses a tagless `switch` (equivalent to `switch true`): `35` hits `c < 36` (`"low"`), `37` hits `c <= 37` (`"normal"`), and `39` hits `default` (`"fever"`).

<!-- page -->

## No Implicit Fallthrough and Narrow Scope

> **Watch out:** Unlike C or JavaScript, Go's `switch` exits automatically after the matching `case` — you never need `break` to stop fallthrough. And remember that a variable declared in `if x := f(); x > 0` does **not** exist after the closing `}` of the `if`/`else` block (`undefined: x`).

<!-- page -->

## Key Points

- `if` and `switch` require braces `{}` and omit parentheses around conditions.
- `if init; cond` keeps temporary variables scoped to the `if`/`else` chain.
- Go `switch` never falls through implicitly and supports multi-value cases and tagless `switch { case cond: }`.

# Constants and Basic I/O

Constants in Go are declared with `const` and evaluated **at compile time**. Go also provides `iota` inside a `const (...)` block to generate clean sequential numbers (`0, 1, 2, ...`) automatically.

For formatting output, the `fmt` package gives you:
- `fmt.Println` — prints with spaces and a trailing newline.
- `fmt.Printf` — formats using verbs (`%d` int, `%s` string, `%.2f` float, `%v` default value, `%T` type).
- `fmt.Sprintf` — returns the formatted `string` instead of printing it.

## Worked Example: `const`, `iota`, and `fmt.Sprintf`

```go
package main

import "fmt"

const (
	LevelInfo = iota
	LevelWarn
	LevelError
)

func main() {
	const pi = 3.14159
	radius := 2.0
	area := pi * radius * radius
	line := fmt.Sprintf("levels=%d,%d,%d area=%.2f", LevelInfo, LevelWarn, LevelError, area)
	fmt.Println(line)
}
```

**Exact output:**
```text
levels=0,1,2 area=12.57
```

**Trace:**
1. `iota` starts at `0` for `LevelInfo` and increments by `1` on each subsequent line (`LevelWarn = 1`, `LevelError = 2`).
2. `const pi = 3.14159` is an untyped floating-point constant that adapts smoothly to `float64` when multiplied by `radius` (`2.0`).
3. `fmt.Sprintf` builds `"levels=0,1,2 area=12.57"` (`12.56636` rounded to 2 decimal places) and `fmt.Println` writes it to stdout.

<!-- page -->

## Package-Level Declarations and Compile-Time Constants

> **Watch out:** Short declaration `:=` is **only allowed inside functions**. Writing `port := 8080` at package level fails to compile (`syntax error: non-declaration statement outside function body`) — use `var port = 8080` or `const port = 8080` at package level. Also, `const` can only hold compile-time values (numbers, booleans, strings), never runtime function calls or slices.

<!-- page -->

## Key Points

- `const` values are computed at compile time; `iota` generates sequential integer constants inside a `const (...)` block.
- `fmt.Printf` prints formatted text; `fmt.Sprintf` returns a formatted `string`.
- Use `var` or `const` at package level; `:=` is valid only inside function bodies.

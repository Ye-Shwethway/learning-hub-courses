# Functions and Multiple Returns

Go functions declare parameter types after parameter names (`func add(a, b int) int`) and natively support **multiple return values** — for example `(int, int)` or `(string, bool)` — without needing a wrapper tuple or struct.

Go also supports **variadic parameters** (`func sum(nums ...int) int`), which receive any number of arguments as a `[]int` slice.

## Worked Example: Multiple Returns and Variadic Functions

```go
package main

import "fmt"

func divMod(a, b int) (int, int) {
	return a / b, a % b
}

func sumAll(nums ...int) int {
	total := 0
	for _, n := range nums {
		total += n
	}
	return total
}

func main() {
	q, r := divMod(17, 5)
	fmt.Printf("q=%d r=%d sum=%d\n", q, r, sumAll(2, 4, 6, 8))
}
```

**Exact output:**
```text
q=3 r=2 sum=20
```

**Trace:**
1. `divMod(17, 5)` returns two `int` values: `3` and `2`, bound to `q` and `r`.
2. `sumAll(2, 4, 6, 8)` packs the four arguments into a `[]int` slice `nums` and sums them to `20`.

<!-- page -->

## Discarding Unused Return Values

> **Watch out:** If a function returns two values (`q, r := divMod(17, 5)`) and you only need `q`, you cannot simply leave `r` unused — Go refuses to compile unused variables. Explicitly discard unwanted values with the blank identifier `_`: `q, _ := divMod(17, 5)`. Never use `_` to silently ignore an `error` return!

<!-- page -->

## Key Points

- Go functions natively return multiple values (`(int, int)`, `(string, error)`).
- Consecutive parameters of the same type can share one type (`a, b int`).
- Variadic parameters (`nums ...int`) accept zero or more arguments as a slice.
- Use `_` to explicitly discard an intentionally unneeded return value.

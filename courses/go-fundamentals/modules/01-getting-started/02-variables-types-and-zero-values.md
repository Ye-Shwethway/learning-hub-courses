# Variables, Types, and Zero Values

Go gives you two ways to declare variables:
- `var name Type = value` (works anywhere; omit `= value` to get the **zero value**).
- `name := value` (short variable declaration, inside functions only; Go infers the type).

Every type in Go has a well-defined **zero value** — there is no uninitialized garbage memory:
- Numbers (`int`, `float64`): `0` / `0.0`
- `bool`: `false`
- `string`: `""` (empty string)

Go never performs implicit numeric conversions: to combine an `int` and a `float64`, convert explicitly with `float64(n)`.

## Worked Example: Zero Values and Explicit Conversion

```go
package main

import "fmt"

func main() {
	var count int
	var ok bool
	var label string

	total := 7
	people := 2
	whole := total / people
	exact := float64(total) / float64(people)

	fmt.Printf("zeros: count=%d ok=%v label=%q\n", count, ok, label)
	fmt.Printf("whole=%d exact=%.1f\n", whole, exact)
}
```

**Exact output:**
```text
zeros: count=0 ok=false label=""
whole=3 exact=3.5
```

**Trace:**
1. `count`, `ok`, and `label` are declared without initializers, so Go sets them to `0`, `false`, and `""`.
2. `7 / 2` divides two `int` values and truncates toward zero, giving `3`.
3. `float64(total) / float64(people)` converts both operands to `float64` first, yielding `3.5`.

<!-- page -->

## Integer Division Truncation

> **Watch out:** Dividing two `int` values in Go **always truncates** toward zero! Even if you assign the result to a `float64`, `float64(7 / 2)` computes `7 / 2 == 3` **first** and converts `3` to `3.0`! Always convert **before** dividing: `float64(7) / float64(2)` gives `3.5`.

<!-- page -->

## Key Points

- Every uninitialized `var` starts at its predictable zero value (`0`, `false`, `""`).
- `:=` declares and infers a variable's type inside functions; `var` works everywhere.
- Go forbids implicit numeric conversions; convert explicitly (`float64(x)`, `int(y)`).
- Integer division truncates toward zero — cast to `float64` *before* dividing when you need decimals.

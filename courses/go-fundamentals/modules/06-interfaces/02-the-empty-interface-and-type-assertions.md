# The Empty Interface and Type Assertions

The empty interface `interface{}` — cleanly aliased as **`any`** in modern Go — specifies zero methods, so **every** Go value satisfies it.

To inspect the concrete value stored inside an `any` (or any interface), Go provides:
1. **Comma-ok type assertion:** `s, ok := v.(string)` — safely checks whether `v` holds a `string`.
2. **Type switch:** `switch x := v.(type) { case int: ... case string: ... }` — branches cleanly across multiple possible concrete types.

## Worked Example: Safe Type Switch on `any`

```go
package main

import "fmt"

func describeAny(v any) string {
	switch x := v.(type) {
	case int:
		return fmt.Sprintf("int:%d", x)
	case string:
		return fmt.Sprintf("str:%s", x)
	case bool:
		return fmt.Sprintf("bool:%v", x)
	default:
		return "other"
	}
}

func main() {
	for _, item := range []any{42, "go", true, 3.14} {
		fmt.Println(describeAny(item))
	}
}
```

**Exact output:**
```text
int:42
str:go
bool:true
other
```

**Trace:**
1. `[]any{42, "go", true, 3.14}` holds four different concrete types inside one slice.
2. `switch x := v.(type)` binds `x` to the concrete type in each matching `case` (`int`, `string`, `bool`), falling through to `default` for `3.14` (`float64`).

<!-- page -->

## Unchecked Type Assertions Panic!

```go
// PANIC: interface conversion: interface {} is int, not string
// var v any = 42
// s := v.(string) // panics!
```

> **Watch out:** A single-value type assertion `s := v.(string)` **panics at runtime** if `v` holds a different type (or `nil`). Always use the two-value comma-ok form `s, ok := v.(string)` or a `type switch` so unexpected types are handled cleanly instead of crashing!

<!-- page -->

## Key Points

- `any` (alias for `interface{}`) accepts any value; use it sparingly when static types or narrow interfaces aren't possible.
- Always use comma-ok (`val, ok := v.(T)`) or `switch x := v.(type)` rather than panicking single-value assertions.

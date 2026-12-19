# First-Class Functions and Closures

Functions in Go are **first-class values**: you can assign them to variables, pass them as arguments (`func(int) bool`), and return them from other functions.

An anonymous function defined inside another function is a **closure**: it remembers and can read or update variables from its enclosing scope even after the outer function has returned.

## Worked Example: Stateful Counter Closure and Higher-Order Filter

```go
package main

import "fmt"

func makeCounter(start int) func() int {
	n := start
	return func() int {
		n++
		return n
	}
}

func filterInts(xs []int, keep func(int) bool) []int {
	out := []int{}
	for _, x := range xs {
		if keep(x) {
			out = append(out, x)
		}
	}
	return out
}

func main() {
	next := makeCounter(10)
	fmt.Println(next(), next(), next())
	evens := filterInts([]int{1, 2, 3, 4, 5, 6}, func(n int) bool { return n%2 == 0 })
	fmt.Println(evens)
}
```

**Exact output:**
```text
11 12 13
[2 4 6]
```

**Trace:**
1. `makeCounter(10)` allocates `n = 10` and returns a closure that captures `n` by reference.
2. Each call to `next()` increments that same `n`, returning `11`, `12`, and `13`.
3. `filterInts` applies the inline predicate `func(n int) bool { return n%2 == 0 }`, returning `[2 4 6]`.

<!-- page -->

## Closures Capture Variables, Not Values

> **Watch out:** A closure captures the **variable itself**, not a snapshot of its value at the moment the closure was created. If two closures share the same outer variable `total`, mutating `total` in one closure changes what the other closure sees! When you want an independent snapshot, pass the value as a parameter or copy it into a new local variable inside the scope.

<!-- page -->

## Key Points

- Functions are values with types like `func(int) bool` and can be passed or returned freely.
- Closures capture outer variables by reference and keep them alive on the heap automatically.
- Watch for shared captured variables when creating multiple closures in the same scope.

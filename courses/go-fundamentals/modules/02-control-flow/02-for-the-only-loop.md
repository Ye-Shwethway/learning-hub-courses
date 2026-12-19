# `for`: The Only Loop

Go has no `while` or `do-while` keywords — `for` handles all four loop styles:
1. Classic 3-part loop: `for i := 0; i < 5; i++ { ... }`
2. Condition-only (while-style): `for n < 100 { n *= 2 }`
3. Infinite loop: `for { ... break }`
4. Range loop: `for i, v := range items { ... }`

## Worked Example: Range Iteration and Updating in Place

```go
package main

import "fmt"

func main() {
	nums := []int{2, 4, 6}

	// Mutating by index updates the slice in place:
	for i := range nums {
		nums[i] *= 10
	}

	sum := 0
	for _, v := range nums {
		sum += v
	}

	fmt.Printf("nums=%v sum=%d\n", nums, sum)
}
```

**Exact output:**
```text
nums=[20 40 60] sum=120
```

**Trace:**
1. `for i := range nums` iterates over indices `0, 1, 2` and multiplies `nums[i]` in place -> `[20, 40, 60]`.
2. `for _, v := range nums` ignores the index with `_` and sums `20 + 40 + 60 = 120`.

<!-- page -->

## `range` Copies Values!

```go
// BUG: mutating v only modifies a local copy, NOT nums!
package main
import "fmt"
func main() {
	nums := []int{1, 2, 3}
	for _, v := range nums {
		v *= 2 // modifies local copy v; nums stays [1 2 3]
	}
	fmt.Println(nums) // prints [1 2 3]
}
```

> **Watch out:** In `for i, v := range slice`, `v` is a **copy** of `slice[i]`. Changing `v = 99` or `v *= 2` never modifies the underlying slice! Whenever you want to mutate elements during iteration, index into the slice directly: `slice[i] *= 2`.

<!-- page -->

## Key Points

- `for` is Go's single loop keyword: 3-part, condition-only, infinite, and `range`.
- Use `_` in `for _, v := range xs` when you don't need the index.
- `range` copies each element into `v`; mutate elements via `xs[i]`, never via `v`.

# Slice Internals, `append`, and Aliasing

`append(s, val)` adds elements to a slice and **returns the updated slice header** — always assign it back (`s = append(s, val)`).

What `append` does depends on capacity:
- If `len(s) < cap(s)`: `append` writes directly into the **existing backing array**!
- If `len(s) == cap(s)`: `append` allocates a new, larger backing array, copies the old elements over, and writes the new element.

## Worked Example: Slice Append Aliasing and Safe Isolation

```go
package main

import "fmt"

func main() {
	// Trap: a and b share a backing array, and b has spare capacity!
	a := []int{1, 2, 3, 4}
	b := a[:2]          // len=2, cap=4 (shares a's array!)
	b = append(b, 99)   // overwrites a[2]!
	fmt.Println("aliased a:", a, "b:", b)

	// Fix: full slice expression c := orig[:2:2] caps capacity at 2,
	// forcing append to allocate a fresh backing array!
	orig := []int{1, 2, 3, 4}
	c := orig[:2:2]     // len=2, cap=2
	c = append(c, 99)   // allocates new array; orig is untouched!
	fmt.Println("safe orig:", orig, "c:", c)
}
```

**Exact output:**
```text
aliased a: [1 2 99 4] b: [1 2 99]
safe orig: [1 2 3 4] c: [1 2 99]
```

**Trace:**
1. `b := a[:2]` has `len=2, cap=4`. Calling `append(b, 99)` fits in the spare capacity and silently overwrites `a[2]` (`3` becomes `99`)!
2. `c := orig[:2:2]` sets `cap(c) = 2`. Now `append(c, 99)` sees `len == cap`, allocates a brand-new backing array, and leaves `orig` untouched as `[1 2 3 4]`.

<!-- page -->

## Always Isolate Before Appending to a Sub-Slice

> **Watch out:** **Slice append aliasing** (two slices sharing one backing array) is one of Go's sneakiest bugs. Whenever you hand out a sub-slice that a caller might `append` to, either cap its capacity with a 3-index slice (`s[lo:hi:hi]`) or make an explicit independent copy with `copy(dst, src)`.

<!-- page -->

## Key Points

- Always capture the return value of `append`: `s = append(s, x)`.
- `append` mutates the shared backing array in place whenever `len < cap`.
- Prevent silent aliasing with `copy(dst, src)` or the 3-index full slice expression `s[lo:hi:hi]`.

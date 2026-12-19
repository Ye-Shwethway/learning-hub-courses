# Arrays and Slices

In Go, **arrays** (`[3]int`) have a fixed size that is part of their type (`[3]int` and `[4]int` are different types!) and are copied by value on assignment.

In everyday Go, you almost always use **slices** (`[]int`) — dynamic, lightweight views over an underlying array. A slice header holds just three words: a pointer to the backing array, a length (`len(s)`), and a capacity (`cap(s)`).

Create slices with:
- A slice literal: `s := []int{10, 20, 30}`
- `make([]int, len, cap)`: allocates a backing array initialized to zero values.
- Slicing an existing array or slice: `s[lo:hi]` (half-open: includes `lo`, excludes `hi`).

## Worked Example: Arrays vs Slices and `make`

```go
package main

import "fmt"

func main() {
	arr := [4]int{10, 20, 30, 40}
	mid := arr[1:3]
	buf := make([]int, 3, 5)
	buf[0] = 99

	fmt.Printf("mid=%v len=%d cap=%d\n", mid, len(mid), cap(mid))
	fmt.Printf("buf=%v len=%d cap=%d\n", buf, len(buf), cap(buf))
}
```

**Exact output:**
```text
mid=[20 30] len=2 cap=3
buf=[99 0 0] len=3 cap=5
```

**Trace:**
1. `arr[1:3]` views indices `1` and `2` (`[20, 30]`), so `len(mid) == 2`. Because `arr` has elements through index `3`, `cap(mid) == 3` (`20, 30, 40`).
2. `make([]int, 3, 5)` creates a length-3 slice of zeros with room to grow to `5` without reallocating. Setting `buf[0] = 99` produces `[99 0 0]`.

<!-- page -->

## Arrays Copy by Value; Slices Share Backing Storage

> **Watch out:** Passing an array `[4]int` to a function copies all 4 elements — edits inside the function will **not** affect the caller's array. By contrast, passing a slice `[]int` copies only the 3-word header, so modifying `s[0] = 99` inside the function mutates the caller's underlying elements!

<!-- page -->

## Key Points

- Arrays (`[N]T`) have fixed compile-time length and copy by value.
- Slices (`[]T`) are the standard sequence type in Go: pointer + `len` + `cap`.
- `make([]T, len, cap)` preallocates zeroed slices; `s[lo:hi]` creates a half-open sub-slice.

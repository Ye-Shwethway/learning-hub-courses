# Pointers vs Values

Go has real pointers (`*T`), without C's dangerous pointer arithmetic:
- `&x` takes the memory address of `x` (producing `*T`).
- `*p` dereferences the pointer to read or write the underlying value.
- A pointer's zero value is `nil`.

Unlike C, returning the address of a local variable (`p := &User{Name: "Ana"}; return p`) is **100% safe** in Go — the compiler's *escape analysis* automatically allocates it on the heap and the garbage collector frees it when no longer referenced.

## Worked Example: Pointer Mutation and Safe `nil` Check

```go
package main

import "fmt"

func increment(p *int) {
	if p == nil {
		return
	}
	*p++
}

func main() {
	n := 10
	increment(&n)
	increment(nil)
	fmt.Println("n =", n)
}
```

**Exact output:**
```text
n = 11
```

**Trace:**
1. `increment(&n)` passes a pointer to `n`; `p != nil`, so `*p++` increments `n` to `11`.
2. `increment(nil)` hits `if p == nil { return }` and exits safely instead of crashing.

<!-- page -->

## Guard Against `nil` Pointer Dereference

```go
// PANIC: runtime error: invalid memory address or nil pointer dereference
// var p *int
// *p = 42
```

> **Watch out:** Dereferencing a `nil` pointer (`*p` or `p.Field` when `p == nil`) panics immediately at runtime! Always check `if p != nil` when accepting a pointer that could legitimately be `nil`. And as a rule of thumb: if any method on a struct needs a pointer receiver, give **all** of its methods pointer receivers for consistency.

<!-- page -->

## Key Points

- `&x` creates a `*T` pointer; `*p` reads or writes the pointed-to value.
- Returning `&localVar` is completely safe in Go thanks to escape analysis.
- Check `p != nil` before dereferencing optional pointers to prevent runtime panics.

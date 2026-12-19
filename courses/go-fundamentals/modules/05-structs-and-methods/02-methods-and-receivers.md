# Methods and Receivers

A **method** in Go is simply a function with a special **receiver** parameter between `func` and the method name:
- **Value receiver:** `func (r Rect) Area() int` — receives a **copy** of `r` (read-only).
- **Pointer receiver:** `func (r *Rect) Scale(k int)` — receives a pointer to `r` so it can **mutate** `r`'s fields in place.

## Worked Example: Value Receiver vs Pointer Receiver

```go
package main

import "fmt"

type Rect struct {
	W, H int
}

func (r Rect) Area() int {
	return r.W * r.H
}

func (r *Rect) Scale(factor int) {
	r.W *= factor
	r.H *= factor
}

func main() {
	r := Rect{W: 3, H: 4}
	fmt.Println("before:", r.Area())
	r.Scale(2) // Go automatically takes (&r).Scale(2)
	fmt.Println("after:", r.Area())
}
```

**Exact output:**
```text
before: 12
after: 48
```

**Trace:**
1. `r.Area()` receives a copy of `Rect{3, 4}` and returns `12`.
2. `r.Scale(2)` automatically takes `&r` and doubles `r.W` to `6` and `r.H` to `8` in place.
3. `r.Area()` now computes `6 * 8 = 48`.

<!-- page -->

## Mutating Inside a Value Receiver Does Nothing!

> **Watch out:** If you write `func (c Counter) Inc() { c.n++ }` with a **value receiver** instead of `func (c *Counter) Inc()`, Go compiles it without complaint — and silently increments a throwaway copy! The caller's `Counter` stays unchanged. Always use a pointer receiver `(t *T)` whenever a method modifies the receiver.

<!-- page -->

## Key Points

- Methods attach to any named type in the same package via a receiver parameter.
- Value receivers `(t T)` operate on a copy; pointer receivers `(t *T)` mutate the original struct.
- Calling a pointer-receiver method on an addressable value (`r.Scale(2)`) automatically takes `&r`.

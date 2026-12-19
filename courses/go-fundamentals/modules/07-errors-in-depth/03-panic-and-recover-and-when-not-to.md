# `panic`, `recover`, and When Not to Use Them

`panic(val)` immediately stops normal execution, unwinds the call stack running all `defer`red functions along the way, and crashes the program unless a deferred function calls **`recover()`**.

In idiomatic Go, **do not use `panic`/`recover` as `try`/`catch`**! Return `error` for every expected failure (bad input, missing files, network timeouts). Reserve `panic` for truly unrecoverable programmer bugs (broken invariants) and `recover` for top-level boundaries (like an HTTP server handler preventing one bad request from crashing the entire server).

## Worked Example: Converting a Panic to an `error` at a Safe Boundary

```go
package main

import "fmt"

func safeRun(fn func()) (err error) {
	defer func() {
		if r := recover(); r != nil {
			err = fmt.Errorf("recovered panic: %v", r)
		}
	}()
	fn()
	return nil
}

func main() {
	err1 := safeRun(func() { fmt.Println("normal work") })
	err2 := safeRun(func() { panic("unexpected nil state") })
	fmt.Println("err1:", err1)
	fmt.Println("err2:", err2)
}
```

**Exact output:**
```text
normal work
err1: <nil>
err2: recovered panic: unexpected nil state
```

**Trace:**
1. First `safeRun` executes `fn()` cleanly; `recover()` sees `nil`, so `err1` is `<nil>`.
2. Second `safeRun` panics with `"unexpected nil state"`. The deferred closure runs during stack unwinding, catches `r`, sets the named return `err`, and returns cleanly to `main`.

<!-- page -->

## `recover()` Only Works Directly Inside a `defer`

> **Watch out:** Calling `recover()` in normal code (outside a `defer`red function) always returns `nil` and **never** stops a panic! It must be called **directly** inside a deferred function (not inside a helper called by the deferred function). And never let `panic` escape a library package boundary — convert internal panics to `error` or avoid panicking altogether.

<!-- page -->

## Key Points

- Use `error` for all normal, recoverable failures; never use `panic`/`recover` for control flow.
- `panic` unwinds the stack, executing `defer`red calls along the way.
- `recover()` only catches a panic when called directly inside a `defer`red function.

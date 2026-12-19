# `defer` and Cleanup

`defer` schedules a function call to run right before the **enclosing function returns** — whether it returns normally or via an early error return. That keeps resource cleanup (`file.Close()`, `mu.Unlock()`) right next to resource acquisition so you never forget it.

Two key rules:
1. Multiple `defer`s run in **LIFO (last-in, first-out)** order, like a stack.
2. Arguments to a deferred call are evaluated **immediately** when the `defer` statement executes, not when the deferred call runs later.

## Worked Example: LIFO Order and Immediate Argument Evaluation

```go
package main

import "fmt"

func runSteps() {
	step := 1
	defer fmt.Println("deferred-first, step =", step)
	step = 2
	defer fmt.Println("deferred-second, step =", step)
	fmt.Println("body, step =", step)
}

func main() {
	runSteps()
}
```

**Exact output:**
```text
body, step = 2
deferred-second, step = 2
deferred-first, step = 1
```

**Trace:**
1. First `defer` captures `step = 1` immediately and pushes the call onto the defer stack.
2. `step` becomes `2`; second `defer` captures `step = 2` and pushes onto the stack.
3. The function body prints `body, step = 2`.
4. As `runSteps` returns, defers pop in LIFO order: `deferred-second` (`2`), then `deferred-first` (`1`).

<!-- page -->

## Never `defer` Resource Cleanup Inside a Loop

```go
// BUG: defer runs when the FUNCTION exits, not when each loop iteration ends!
// Opening 10,000 files in a loop with `defer f.Close()` holds all 10,000 open until return.
```

> **Watch out:** Placing `defer resource.Close()` inside a `for` loop does **not** close the resource at the end of each iteration — every deferred call piles up until the entire enclosing function returns, exhausting file descriptors or holding locks too long! Fix it by extracting the loop body into a small helper function so `defer` runs at the end of each iteration.

<!-- page -->

## Key Points

- `defer` runs when the enclosing **function** returns, even on early return paths.
- Deferred calls execute in LIFO (reverse) order, and their arguments are evaluated immediately.
- Avoid `defer` inside loops; extract the loop body into a helper function so cleanup happens every iteration.

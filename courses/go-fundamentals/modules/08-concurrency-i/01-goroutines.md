# Goroutines

A **goroutine** is a lightweight concurrent function launched with the `go` keyword (`go work()`). Unlike OS threads (which cost megabytes of stack), a goroutine starts with roughly 2 KB of stack and is multiplexed onto OS threads by Go's runtime scheduler — so a single Go program can run tens of thousands of goroutines effortlessly.

When `main()` returns, the entire program exits immediately, terminating any unfinished goroutines. To wait cleanly for a set of goroutines to complete, use **`sync.WaitGroup`**:
- `wg.Add(1)` **before** launching the goroutine.
- `defer wg.Done()` at the start of the goroutine.
- `wg.Wait()` to block until the counter reaches zero.

## Worked Example: Deterministic Concurrent Work with `sync.WaitGroup`

```go
package main

import (
	"fmt"
	"sync"
)

func main() {
	inputs := []int{2, 4, 6, 8}
	results := make([]int, len(inputs))

	var wg sync.WaitGroup
	for i, val := range inputs {
		wg.Add(1)
		go func(idx, n int) {
			defer wg.Done()
			results[idx] = n * n
		}(i, val)
	}

	wg.Wait()
	fmt.Println("squares:", results)
}
```

**Exact output:**
```text
squares: [4 16 36 64]
```

**Trace:**
1. `results` is preallocated to length 4 so each goroutine writes strictly to its own distinct index `results[idx]` (zero shared writes!).
2. Each iteration calls `wg.Add(1)` before `go func(idx, n int)` and passes `i, val` as explicit parameters.
3. `wg.Wait()` blocks until all 4 goroutines call `wg.Done()`, then `main` prints `[4 16 36 64]` deterministically every single time.

<!-- page -->

## Never Synchronize with `time.Sleep`

> **Watch out:** Calling `time.Sleep(100 * time.Millisecond)` to "wait" for goroutines is flaky and broken — on a busy machine, `main()` may exit before the goroutines finish, killing them mid-work! Always synchronize completion explicitly with `sync.WaitGroup` (or channels), and always call `wg.Add(1)` **before** the `go` statement (never inside the goroutine, where `wg.Wait()` could race past it).

<!-- page -->

## Key Points

- `go fn()` launches a lightweight concurrent goroutine managed by the Go runtime.
- `main()` exiting immediately terminates all other goroutines.
- Use `sync.WaitGroup` (`wg.Add(1)` before `go`, `defer wg.Done()` inside, `wg.Wait()` after) for deterministic completion.

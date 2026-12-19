# Mutexes and Shared State

Channels shine for passing ownership and pipelines, but for simple shared state like an in-memory counter or cache, **`sync.Mutex`** is cleaner and faster.

Wrap every read and write of shared data in `mu.Lock()` and `defer mu.Unlock()`. Always use a **pointer receiver** on structs that embed or hold a `sync.Mutex` — copying a `sync.Mutex` by value breaks locking (`go vet` even flags copied locks!).

## Worked Example: Thread-Safe Counter with `sync.Mutex`

```go
package main

import (
	"fmt"
	"sync"
)

type SafeCounter struct {
	mu    sync.Mutex
	count int
}

func (c *SafeCounter) Inc() {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.count++
}

func (c *SafeCounter) Value() int {
	c.mu.Lock()
	defer c.mu.Unlock()
	return c.count
}

func main() {
	var c SafeCounter
	var wg sync.WaitGroup
	for i := 0; i < 50; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			c.Inc()
		}()
	}
	wg.Wait()
	fmt.Println("count =", c.Value())
}
```

**Exact output:**
```text
count = 50
```

**Trace:**
1. 50 goroutines concurrently call `c.Inc()`.
2. `c.mu.Lock()` ensures only one goroutine enters `c.count++` at a time, and `defer c.mu.Unlock()` guarantees the lock is released even on early returns.
3. After `wg.Wait()`, `c.Value()` is guaranteed to be exactly `50`.

<!-- page -->

## Data Races in Miniature and Go's Race Detector

```go
// RACE: without a mutex, two goroutines executing `count++` read-modify-write
// the same memory concurrently and silently lose increments!
```

> **Watch out:** A **data race** occurs whenever two goroutines access the same variable concurrently and at least one access is a write — for example, `count++` or writing to a shared `map` from two goroutines without a mutex (concurrent map writes actually crash Go with `fatal error: concurrent map writes`). In real projects, run **`go test -race`** (Go's built-in race detector) and **`go vet`** regularly; note that our single-file course runner executes plain `go run` without `-race` (which requires a C compiler/CGO on Windows), so always protect shared state with a `sync.Mutex` by design.

<!-- page -->

## Key Points

- Protect shared mutable state (counters, maps, caches) with `sync.Mutex` (`mu.Lock(); defer mu.Unlock()`).
- Always use pointer receivers on structs holding a `sync.Mutex` — never copy a mutex by value.
- Use `go test -race` and `go vet` in real projects to catch data races and copied locks early.

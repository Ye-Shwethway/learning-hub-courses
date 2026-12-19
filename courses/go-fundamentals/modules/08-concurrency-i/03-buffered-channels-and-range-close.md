# Buffered Channels, `range`, and `close`

A **buffered channel** (`ch := make(chan int, 3)`) holds up to 3 values in an internal FIFO queue. Sends proceed without blocking until the buffer is full; receives proceed without blocking while the buffer is non-empty.

When a sender finishes producing a stream of values, it calls **`close(ch)`** to signal "no more values are coming":
- `for v := range ch` receives every value until `ch` is closed and drained, then exits cleanly.
- `v, ok := <-ch` returns `ok == false` (and the zero value) once `ch` is closed and empty.

## Worked Example: Producer-Consumer Stream with `close` and `range`

```go
package main

import "fmt"

func generate(n int) <-chan int {
	ch := make(chan int, 2)
	go func() {
		defer close(ch)
		for i := 1; i <= n; i++ {
			ch <- i * 10
		}
	}()
	return ch
}

func main() {
	out := []int{}
	for v := range generate(4) {
		out = append(out, v)
	}
	fmt.Println("stream:", out)
}
```

**Exact output:**
```text
stream: [10 20 30 40]
```

**Trace:**
1. `generate(4)` creates a buffered channel of capacity 2 and spawns a producer goroutine with `defer close(ch)`.
2. The producer sends `10, 20, 30, 40` in order, then closes `ch`.
3. `for v := range generate(4)` reads all four values in FIFO order and stops automatically when `ch` closes.

<!-- page -->

## Only the Sender Closes a Channel

> **Watch out:** Sending on a closed channel (`ch <- 1` after `close(ch)`) **panics immediately** (`send on closed channel`), and closing an already-closed channel also panics! Always follow the golden rule: **only the sender closes a channel, never the receiver**. (And if you forget to close a channel that a receiver is `range`-ing over, the receiver blocks forever in a deadlock!)

<!-- page -->

## Key Points

- `make(chan T, cap)` creates a FIFO buffered channel that blocks sends only when full.
- `close(ch)` signals end-of-stream so `for v := range ch` exits cleanly.
- Only the sender should close a channel; sending on or double-closing a closed channel panics.

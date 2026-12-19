# Channels

Go's concurrency motto is: **"Do not communicate by sharing memory; instead, share memory by communicating."**

A **channel** (`ch := make(chan int)`) is a typed pipe connecting goroutines:
- `ch <- val` sends `val` into the channel.
- `val := <-ch` receives a value from the channel.

An **unbuffered** channel (`make(chan int)`) has capacity 0: a send blocks until another goroutine is ready to receive, and a receive blocks until another goroutine sends. That means every send/receive is a **synchronization point**!

## Worked Example: Synchronizing Two Goroutines via an Unbuffered Channel

```go
package main

import "fmt"

func sumPart(nums []int, out chan<- int) {
	total := 0
	for _, n := range nums {
		total += n
	}
	out <- total
}

func main() {
	nums := []int{1, 2, 3, 4, 5, 6}
	leftCh := make(chan int)
	rightCh := make(chan int)

	go sumPart(nums[:3], leftCh)
	go sumPart(nums[3:], rightCh)

	left := <-leftCh
	right := <-rightCh
	fmt.Printf("left=%d right=%d total=%d\n", left, right, left+right)
}
```

**Exact output:**
```text
left=6 right=15 total=21
```

**Trace:**
1. Two separate unbuffered channels `leftCh` and `rightCh` receive the two half-sums (`1+2+3=6` and `4+5+6=15`).
2. `main` blocks on `<-leftCh` until the left goroutine sends `6`, then blocks on `<-rightCh` until the right goroutine sends `15`.
3. Because each goroutine has its own channel, the printed line is 100% deterministic: `left=6 right=15 total=21`.

<!-- page -->

## Goroutine Leaks on a Blocked Send

```go
// LEAK: if the caller returns early without reading `ch`, the goroutine
// trying to send `ch <- result` blocks FOREVER and leaks memory!
// ch := make(chan int) // unbuffered!
// go func() { ch <- compute() }()
// if earlyExit { return } // goroutine is now stuck forever!
```

> **Watch out:** **Goroutine leaks** happen when a goroutine tries to send on an unbuffered channel that nobody will ever read from (for example, after a timeout or early return). The leaked goroutine is **not** garbage-collected — it stays parked in memory for the life of the process! Fix one-shot result channels by giving them a buffer of 1 (`make(chan int, 1)`) so the sender can deposit its result and exit even if the receiver walked away.

<!-- page -->

## Key Points

- `make(chan T)` creates an unbuffered channel where sends and receives synchronize directly.
- Use directional channel parameter types (`chan<- T` send-only, `<-chan T` receive-only) to make intent compiler-checked.
- Avoid goroutine leaks on blocked sends by ensuring every send has a receiver or using a buffered result channel (`make(chan T, 1)`).

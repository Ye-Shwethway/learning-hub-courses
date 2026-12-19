# `select` and Timeouts

`select` is like a `switch` for channel operations: it blocks until **one** of its `case` channel sends or receives is ready, then executes that case. (If multiple cases are ready simultaneously, Go chooses one pseudo-randomly to prevent starvation.)

Combined with `time.After(d)` — which returns a channel that fires after duration `d` — `select` gives you clean, built-in **timeouts** in three lines of code!

## Worked Example: Fast Reply vs Timeout with `select`

```go
package main

import (
	"fmt"
	"time"
)

func fetchWithTimeout(ch <-chan string, timeout time.Duration) string {
	select {
	case msg := <-ch:
		return "ok:" + msg
	case <-time.After(timeout):
		return "timeout"
	}
}

func main() {
	fast := make(chan string, 1)
	fast <- "pong"
	slow := make(chan string) // never sends

	fmt.Println(fetchWithTimeout(fast, 100*time.Millisecond))
	fmt.Println(fetchWithTimeout(slow, 15*time.Millisecond))
}
```

**Exact output:**
```text
ok:pong
timeout
```

**Trace:**
1. `fast` already holds `"pong"`, so `select` immediately takes `case msg := <-ch` and returns `"ok:pong"`.
2. `slow` has no sender, so after `15ms`, `<-time.After(15*time.Millisecond)` fires and `select` returns `"timeout"`.

<!-- page -->

## Avoiding Busy-Wait `default` Loops

> **Watch out:** Adding a `default:` case makes `select` **non-blocking** — if no channel is ready, `default` runs immediately. That is useful for a single non-blocking poll (`tryReceive`), but putting `default:` inside a `for { select { ... default: } }` loop turns it into a **100% CPU busy-spin**! Omit `default` whenever you want to wait efficiently for a channel event.

<!-- page -->

## Key Points

- `select` waits on multiple channel sends/receives simultaneously and runs whichever becomes ready first.
- `case <-time.After(d):` implements clean per-operation timeouts.
- Use `default:` only for one-shot non-blocking polls, never inside a tight `for` loop.

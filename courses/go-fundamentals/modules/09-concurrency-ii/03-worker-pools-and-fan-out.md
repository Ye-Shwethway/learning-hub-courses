# Worker Pools and Fan-Out

A **worker pool** is Go's classic production concurrency pattern: instead of spawning a new goroutine for every single job, you start a **fixed number of worker goroutines** (`N`) that all pull from one shared `jobs` channel and send outputs to one `results` channel (*fan-out / fan-in*).

Clean shutdown takes three steps:
1. Producer sends all jobs into `jobs` and calls `close(jobs)`.
2. A closer goroutine calls `wg.Wait()` and then `close(results)` once every worker finishes.
3. The caller `range`s over `results` until it closes, collecting or sorting results deterministically.

## Worked Example: Fixed 3-Worker Pool with Deterministic Sum

```go
package main

import (
	"fmt"
	"sync"
)

func runPool(inputs []int, numWorkers int) int {
	jobs := make(chan int, len(inputs))
	results := make(chan int, len(inputs))

	var wg sync.WaitGroup
	for w := 0; w < numWorkers; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for n := range jobs {
				results <- n * n
			}
		}()
	}

	for _, v := range inputs {
		jobs <- v
	}
	close(jobs)

	go func() {
		wg.Wait()
		close(results)
	}()

	total := 0
	for r := range results {
		total += r
	}
	return total
}

func main() {
	fmt.Println("sum of squares:", runPool([]int{1, 2, 3, 4, 5}, 3))
}
```

**Exact output:**
```text
sum of squares: 55
```

**Trace:**
1. 3 worker goroutines all range over `jobs`, computing `n * n` and pushing into `results`.
2. After all 5 jobs are enqueued, `close(jobs)` tells workers no more jobs will arrive.
3. When all 3 workers exit, the closer goroutine closes `results`, and the `for r := range results` loop sums `1 + 4 + 9 + 16 + 25 = 55` deterministically regardless of worker scheduling!

<!-- page -->

## Bound Concurrency Instead of Spawning Unbounded Goroutines

> **Watch out:** Even though goroutines are cheap, spawning one goroutine per item on a million-row input (`for _, row := range rows { go callDB(row) }`) can exhaust memory, sockets, or database connection pools! Use a fixed worker pool (`numWorkers = 4` or `8`) to bound resource usage while keeping throughput high.

<!-- page -->

## Key Points

- A worker pool bounds concurrency to a fixed number of goroutines pulling from a shared `jobs` channel.
- Close `jobs` after enqueuing all work; wait on `sync.WaitGroup` in a separate goroutine to close `results`.
- Aggregate with commutative operations (sums) or sort keyed outputs so concurrent results stay deterministic.

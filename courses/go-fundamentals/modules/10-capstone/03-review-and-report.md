# Review and Report

To finish our CLI log analyzer, we connect the reader, parser, counter map, and deterministic sorted writer into one clean `writeReport(r io.Reader, w io.Writer) error` pipeline — then review every Go quality gate:
- `gofmt` clean formatting.
- `go vet` zero warnings (no copied locks, no bad `Printf` verbs, no shadowed `err`).
- `go test -race` clean in multi-goroutine code.
- Deterministic output: always sort map keys (`sort.Strings`) before writing reports.

## Worked Example: End-to-End Deterministic Service Report

```go
package main

import (
	"bufio"
	"bytes"
	"fmt"
	"io"
	"sort"
	"strings"
)

func writeReport(r io.Reader, w io.Writer) error {
	sc := bufio.NewScanner(r)
	counts := make(map[string]int)
	malformed := 0

	for sc.Scan() {
		line := strings.TrimSpace(sc.Text())
		if line == "" {
			continue
		}
		parts := strings.SplitN(line, "|", 3)
		if len(parts) != 3 || parts[1] == "" {
			malformed++
			continue
		}
		counts[parts[1]]++
	}
	if err := sc.Err(); err != nil {
		return err
	}

	keys := make([]string, 0, len(counts))
	for k := range counts {
		keys = append(keys, k)
	}
	sort.Strings(keys)

	for _, k := range keys {
		if _, err := fmt.Fprintf(w, "%s: %d\n", k, counts[k]); err != nil {
			return err
		}
	}
	_, err := fmt.Fprintf(w, "malformed: %d\n", malformed)
	return err
}

func main() {
	raw := "INFO|web|ok\nERROR|db|fail\nWARN|web|slow\nbadline\n"
	var buf bytes.Buffer
	if err := writeReport(strings.NewReader(raw), &buf); err != nil {
		panic(err)
	}
	fmt.Print(buf.String())
}
```

**Exact output:**
```text
db: 1
web: 2
malformed: 1
```

**Trace:**
1. `writeReport` counts valid service names into `counts` (`make(map[string]int)`) and tallies `"badline"` under `malformed`.
2. `keys` are extracted and sorted with `sort.Strings(keys)` (`["db", "web"]`).
3. Every `fmt.Fprintf` write checks its `error`, producing a 100% deterministic report in `buf`.

<!-- page -->

## Never Format Unsorted Maps into Reports

> **Watch out:** Iterating `for svc, n := range counts` directly into `fmt.Fprintf(w, ...)` will print `db` before `web` on one run and `web` before `db` on the next! Always extract and sort keys with `sort.Strings(keys)` before formatting reports or asserting output in tests.

<!-- page -->

## Key Points

- Connect `io.Reader` -> parser -> `make(map[...])` -> `sort.Strings` -> `io.Writer` for clean, testable CLI pipelines.
- Count malformed lines explicitly instead of panicking or silently ignoring data quality errors.
- You have completed Go Fundamentals: zero values, `defer`, slices, maps, structs, interfaces, error wrapping, goroutines, channels, `select`, mutexes, and worker pools!

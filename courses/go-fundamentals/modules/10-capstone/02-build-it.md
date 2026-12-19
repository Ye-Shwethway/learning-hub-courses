# Build It: Parsing and Filtering Logs

Now we implement the core log parser and stream filter for `LEVEL|SERVICE|MESSAGE` lines (for example, `ERROR|db|disk full`).

Using `strings.SplitN(line, "|", 3)` ensures that any `|` character inside the message body stays intact, and `bufio.Scanner` reads lines cleanly from any `io.Reader` (stripping both `\n` and Windows `\r\n` automatically).

## Worked Example: Streaming Log Parser and Filter

```go
package main

import (
	"bufio"
	"errors"
	"fmt"
	"io"
	"strings"
)

type LogEntry struct {
	Level   string
	Service string
	Message string
}

func parseLogLine(line string) (LogEntry, error) {
	parts := strings.SplitN(strings.TrimSpace(line), "|", 3)
	if len(parts) != 3 || parts[0] == "" || parts[1] == "" {
		return LogEntry{}, errors.New("malformed log line")
	}
	return LogEntry{Level: parts[0], Service: parts[1], Message: parts[2]}, nil
}

func filterByService(r io.Reader, service string) ([]LogEntry, error) {
	sc := bufio.NewScanner(r)
	var out []LogEntry
	for sc.Scan() {
		if strings.TrimSpace(sc.Text()) == "" {
			continue
		}
		entry, err := parseLogLine(sc.Text())
		if err != nil {
			continue
		}
		if entry.Service == service {
			out = append(out, entry)
		}
	}
	return out, sc.Err()
}

func main() {
	raw := "INFO|web|started\nERROR|db|timeout|retry\nWARN|web|slow\n"
	hits, err := filterByService(strings.NewReader(raw), "db")
	fmt.Printf("hits=%+v err=%v\n", hits, err)
}
```

**Exact output:**
```text
hits=[{Level:ERROR Service:db Message:timeout|retry}] err=<nil>
```

**Trace:**
1. `bufio.Scanner` streams each line from `strings.NewReader(raw)`.
2. `parseLogLine` splits with `SplitN(..., "|", 3)` so `"timeout|retry"` stays intact as `Message`.
3. `filterByService` keeps only entries where `Service == "db"` and returns `sc.Err()` so any underlying read error is never hidden.

<!-- page -->

## Always Check `scanner.Err()`

> **Watch out:** `for scanner.Scan()` stops on **both** normal EOF and real I/O errors! If you forget to check `scanner.Err()` after the loop, read errors are silently swallowed and your tool reports partial data as if nothing went wrong.

<!-- page -->

## Key Points

- `strings.SplitN(s, "|", 3)` keeps delimiter characters inside the final message field intact.
- `bufio.Scanner` streams lines from any `io.Reader` and strips both `\n` and `\r\n`.
- Always return or check `scanner.Err()` after a `scanner.Scan()` loop.

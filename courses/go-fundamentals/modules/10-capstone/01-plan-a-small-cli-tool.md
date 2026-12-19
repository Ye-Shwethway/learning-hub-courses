# Plan a Small CLI Tool

In this 3-lesson capstone, you will design, build, and review a small Go CLI log-analyzer tool — combining structs, interfaces (`io.Reader`/`io.Writer`), error wrapping, maps, and deterministic reporting.

Idiomatic Go CLI architecture keeps `func main()` tiny (5–10 lines) and passes explicit arguments and I/O streams into a testable `run(args []string, r io.Reader, w io.Writer) error` function:
1. `parseArgs(args []string) (Config, error)` validates flags/arguments cleanly.
2. Core functions read from `io.Reader` and write to `io.Writer`, so every test runs 100% offline in memory.

## Worked Example: Testable CLI Argument Parser

```go
package main

import (
	"errors"
	"fmt"
	"strings"
)

type Config struct {
	Level string
	Query string
}

func parseArgs(args []string) (Config, error) {
	if len(args) < 2 {
		return Config{}, errors.New("usage: logscan <INFO|WARN|ERROR> <query>")
	}
	lvl := strings.ToUpper(args[0])
	switch lvl {
	case "INFO", "WARN", "ERROR":
		return Config{Level: lvl, Query: args[1]}, nil
	default:
		return Config{}, fmt.Errorf("unknown level: %s", args[0])
	}
}

func main() {
	cfg, err := parseArgs([]string{"warn", "timeout"})
	fmt.Printf("ok: %+v err=%v\n", cfg, err)
	_, err2 := parseArgs([]string{"trace", "timeout"})
	fmt.Println("bad:", err2)
}
```

**Exact output:**
```text
ok: {Level:WARN Query:timeout} err=<nil>
bad: unknown level: trace
```

**Trace:**
1. `parseArgs([]string{"warn", "timeout"})` uppercases `"warn"` -> `"WARN"`, matches the valid `switch` case, and returns `Config{Level: "WARN", Query: "timeout"}` with `nil` error.
2. `parseArgs([]string{"trace", "timeout"})` hits `default` and returns a descriptive `error` without calling `os.Exit` or `panic`.

<!-- page -->

## Keep `os.Args` and `os.Exit` Strictly Inside `main()`

> **Watch out:** Calling `os.Exit(1)` or reading `os.Args` directly inside helper functions skips `defer`red cleanups and makes your CLI nearly impossible to unit test! Return `error` from `run(...)` and let `main()` be the only place that prints the error and exits non-zero.

<!-- page -->

## Key Points

- Keep `main()` thin; put CLI logic in `run(args []string, r io.Reader, w io.Writer) error`.
- Validate CLI arguments into a typed `Config` struct at the boundary and return `error` on invalid usage.
- Avoid `os.Exit` inside library or helper functions so `defer`s run and tests stay fast.

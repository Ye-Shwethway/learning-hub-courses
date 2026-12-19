# Small Interfaces, Big Design

A famous Go proverb says: **"The bigger the interface, the weaker the abstraction."** The most powerful interfaces in Go's standard library have just **one method**:
- `io.Reader`: `Read(p []byte) (n int, err error)`
- `io.Writer`: `Write(p []byte) (n int, err error)`
- `fmt.Stringer`: `String() string`

Because `os.File`, `strings.Reader`, `bytes.Buffer`, and network connections all implement `io.Reader` / `io.Writer`, a function that takes `io.Reader` works on files, HTTP bodies, and in-memory test strings with **zero** mocking frameworks!

## Worked Example: Writing Against `io.Reader` and `io.Writer` Offline

```go
package main

import (
	"bytes"
	"fmt"
	"io"
	"strings"
)

func shoutCopy(dst io.Writer, src io.Reader) (int, error) {
	data, err := io.ReadAll(src)
	if err != nil {
		return 0, err
	}
	upper := strings.ToUpper(string(data))
	return io.WriteString(dst, upper)
}

func main() {
	src := strings.NewReader("go interfaces rock")
	var dst bytes.Buffer
	n, err := shoutCopy(&dst, src)
	fmt.Printf("n=%d err=%v out=%q\n", n, err, dst.String())
}
```

**Exact output:**
```text
n=18 err=<nil> out="GO INTERFACES ROCK"
```

**Trace:**
1. `strings.NewReader(...)` satisfies `io.Reader` in memory; `&dst` (`*bytes.Buffer`) satisfies `io.Writer` in memory.
2. `shoutCopy` reads all bytes from `src`, uppercases them, and writes 18 bytes to `dst`.
3. `dst.String()` returns `"GO INTERFACES ROCK"` — tested 100% offline with zero disk I/O!

<!-- page -->

## Accept Interfaces, Return Concrete Structs

> **Watch out:** Define small 1–2 method interfaces at the **consumer** (where they are needed), not massive 15-method interfaces upfront. Follow the Go idiom **"accept interfaces, return concrete structs"**: accepting `io.Reader` maximizes flexibility for callers, while returning a concrete type lets callers use all of its methods without type assertions.

<!-- page -->

## Key Points

- Small 1-method interfaces (`io.Reader`, `io.Writer`) compose cleanly across files, networks, and in-memory buffers.
- Use `strings.NewReader` and `bytes.Buffer` to test I/O logic 100% offline.
- Accept small interfaces in function parameters; return concrete types from constructors.

# Hello Go and the Toolchain

Go is a statically typed, compiled language built for fast compilation, readable code, and effortless concurrency. Every executable Go program starts with `package main` and a `func main()` entry point.

Go ships with a batteries-included toolchain:
- `go run file.go` compiles and executes your program in one step (fast enough to feel like a script).
- `gofmt` formats every Go file to one universal style — no formatting debates.
- `go vet` catches subtle bugs (like wrong `Printf` verbs or copied locks) at compile time.

## Worked Example: Your First Go Program

```go
package main

import "fmt"

func main() {
	lang := "Go"
	fmt.Println("Hello,", lang)
	fmt.Printf("2 + 3 = %d\n", 2+3)
}
```

**Exact output:**
```text
Hello, Go
2 + 3 = 5
```

**Trace:**
1. `package main` tells the compiler this file builds an executable binary rather than a library package.
2. `import "fmt"` brings in the standard formatting package.
3. Inside `func main()`, `lang := "Go"` declares and initializes a `string` variable.
4. `fmt.Println("Hello,", lang)` prints both arguments separated by a space plus a newline; `fmt.Printf` substitutes `5` into `%d`.

<!-- page -->

## Strict Compiler Hygiene

Go's compiler treats unused imports and unused local variables as **hard compile errors**, not warnings. That keeps every file clean and catches typos immediately.

> **Watch out:** Leaving an unused `import "fmt"` or an unused `x := 10` will refuse to compile (`imported and not used` / `declared and not used`). Also keep the opening brace `{` on the **same line** as `func main()` — Go's automatic semicolon insertion inserts a `;` if `{` is placed on the next line, causing a syntax error.

<!-- page -->

## Key Points

- Every standalone Go executable declares `package main` and `func main()`.
- `go run` compiles and runs in one command; `gofmt` standardizes formatting; `go vet` checks for common mistakes.
- Unused imports and unused local variables are compile errors in Go.
- Opening braces `{` must stay on the same line as `func`, `if`, or `for`.

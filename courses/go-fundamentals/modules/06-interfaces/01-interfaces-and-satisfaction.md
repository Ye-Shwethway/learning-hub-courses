# Interfaces and Satisfaction

In Go, an **interface** specifies a set of method signatures. Any type that implements those methods satisfies the interface **implicitly** — there is no `implements` keyword!

One of the most famous standard library interfaces is `fmt.Stringer`:
```go
type Stringer interface {
	String() string
}
```
Any type with a `String() string` method is automatically formatted by `fmt.Println` and `fmt.Sprintf("%s", x)`.

## Worked Example: Implicit Interface Satisfaction and `fmt.Stringer`

```go
package main

import "fmt"

type Describer interface {
	Describe() string
}

type Server struct {
	Name string
	Port int
}

func (s Server) Describe() string {
	return fmt.Sprintf("server:%s:%d", s.Name, s.Port)
}

func (s Server) String() string {
	return s.Describe()
}

func printInfo(d Describer) {
	fmt.Println(d.Describe())
}

func main() {
	s := Server{Name: "web-01", Port: 443}
	printInfo(s)
	fmt.Println("stringer:", s)
}
```

**Exact output:**
```text
server:web-01:443
stringer: server:web-01:443
```

**Trace:**
1. `Server` never mentions `Describer` or `fmt.Stringer`, yet satisfies both simply by defining `Describe() string` and `String() string`.
2. `printInfo(s)` calls `d.Describe()` -> `server:web-01:443`.
3. `fmt.Println("stringer:", s)` detects `fmt.Stringer` and calls `s.String()`.

<!-- page -->

## Pointer Receiver vs Value Receiver Satisfaction

> **Watch out:** If `Describe()` has a **pointer receiver** (`func (s *Server) Describe() string`), then `*Server` satisfies `Describer`, while a plain value `Server` does **not**! Passing `Server{}` to `printInfo(d Describer)` will fail with `Server does not implement Describer (method Describe has pointer receiver)` — pass `&s` instead.

<!-- page -->

## Key Points

- Interfaces in Go are satisfied implicitly — no `implements` declaration needed.
- Implementing `String() string` satisfies `fmt.Stringer` for custom `fmt` printing.
- Value receivers satisfy an interface for both `T` and `*T`; pointer receivers satisfy it only for `*T`.

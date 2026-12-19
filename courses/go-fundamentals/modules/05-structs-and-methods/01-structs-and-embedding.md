# Structs and Embedding

A Go **`struct`** groups named fields into a composite value type (`type Server struct { Host string; Port int }`). Always construct structs with **named fields** (`Server{Host: "10.0.0.1", Port: 443}`); any omitted field takes its zero value.

Go has no class inheritance. Instead, it uses **struct embedding**: placing one struct type anonymously inside another promotes the embedded struct's fields and methods directly onto the outer struct.

## Worked Example: Struct Construction and Embedding

```go
package main

import "fmt"

type Endpoint struct {
	Host string
	Port int
}

type Service struct {
	Name string
	Endpoint
}

func main() {
	svc := Service{
		Name:     "auth",
		Endpoint: Endpoint{Host: "10.0.0.5", Port: 8443},
	}
	fmt.Printf("%s -> %s:%d\n", svc.Name, svc.Host, svc.Port)
}
```

**Exact output:**
```text
auth -> 10.0.0.5:8443
```

**Trace:**
1. `Service` embeds `Endpoint` without a field name.
2. `Endpoint`'s `Host` and `Port` fields are promoted, so `svc.Host` and `svc.Port` work directly (as well as `svc.Endpoint.Host`).
3. `fmt.Printf` outputs `auth -> 10.0.0.5:8443`.

<!-- page -->

## Embedding Is Composition, Not Inheritance

> **Watch out:** Struct embedding is **composition**, not subclassing! A `Service` is **not** an `Endpoint` — you cannot pass a `Service` to a function expecting `Endpoint` (pass `svc.Endpoint` explicitly). Also prefer named field literals (`Endpoint{Host: "x", Port: 80}`) over positional literals (`Endpoint{"x", 80}`), which break silently or fail to compile whenever a field is added or reordered.

<!-- page -->

## Key Points

- `type Name struct { ... }` defines a composite value type; omitted fields get zero values.
- Always construct structs using named fields for clarity and forward compatibility.
- Embedding promotes fields and methods via composition, not inheritance.

# Hello Rust and the Toolchain

Rust is a compiled systems language that gives you C-like speed without a garbage collector and without memory-safety bugs. Instead of checking memory at runtime, Rust's compiler (`rustc`) checks ownership and types before your program ever runs.

Every standalone Rust executable starts at a function named `main`. Unlike Python or JavaScript, Rust compiles your `.rs` source file directly into a native binary executable, which the operating system then runs.

## Worked Example: Your First Rust Program

```rust
fn main() {
    let language = "Rust";
    println!("Hello, {}!", language);
    println!("2 + 3 = {}", 2 + 3);
}
```

**Exact output:**
```text
Hello, Rust!
2 + 3 = 5
```

**Trace:**
1. `fn main()` declares the entry point that the OS calls when the compiled binary starts.
2. `let language = "Rust";` binds the name `language` to the string slice `"Rust"`.
3. `println!("Hello, {}!", language);` invokes the `println!` **macro** (note the `!`). The `{}` placeholder is replaced by `language`, printing `Hello, Rust!` followed by a newline.
4. The second `println!` evaluates `2 + 3` to `5` and substitutes it into `{}` to print `2 + 3 = 5`.

<!-- page -->

## `rustc`, `cargo`, and Macros

When you build a multi-file Rust project in the real world, you use **`cargo`** — Rust's build tool and package manager (`cargo new`, `cargo run`, `cargo test`). In this course, every exercise is a single self-contained `.rs` file compiled directly with `rustc --edition 2021` so you can focus purely on the language with zero project-setup friction.

Notice the exclamation mark in `println!`. In Rust, `!` means you are calling a **macro**, not an ordinary function. Macros expand into Rust code at compile time, which is how `println!` can check your `{}` placeholders against the number of arguments before the program even runs.

> **Watch out:** Do not forget the `!` on `println!` and do not use single quotes for strings. Writing `println("hi");` fails to compile because `println` is a macro, not a function. Writing `'hi'` also fails because single quotes `'a'` are strictly for a single Unicode scalar `char`, whereas double quotes `"hi"` are for string slices.

<!-- page -->

## Key Points

- `fn main()` is the required entry point for every executable Rust program.
- `rustc` compiles `.rs` source files into a native executable; `cargo` wraps `rustc` for multi-file projects and dependencies.
- `println!` is a macro (marked by `!`) that formats values into `{}` placeholders and checks argument counts at compile time.
- Double quotes `"..."` create string slices; single quotes `'a'` are reserved for single `char` values.

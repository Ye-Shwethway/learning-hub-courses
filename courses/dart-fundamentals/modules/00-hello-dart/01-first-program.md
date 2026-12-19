# Your First Dart Program

Every Dart program begins running at one special function named **`main()`**. When you click **Run**, the Dart virtual machine looks for `void main() { ... }` and executes the statements inside its curly braces from top to bottom.

```dart
void main() {
  print('Hello, Dart!');
}
```

### Trace

1. Dart locates `void main()` and enters the opening brace `{`.
2. It runs `print('Hello, Dart!');`, sending the text `Hello, Dart!` to the console followed by a newline.
3. It reaches the closing brace `}` and the program exits cleanly.

<!-- page -->

## Printing Multiple Lines and Semicolons

Each call to `print(...)` writes one line to the console. Text values — called **string literals** — are wrapped in single quotes (`'...'`) or double quotes (`"..."`). Every statement in Dart ends with a **semicolon** (`;`).

```dart
void main() {
  print('First line');
  print('Second line');
}
```

### Trace

1. Line 2 prints `First line` and moves the console cursor to a new line.
2. Line 3 prints `Second line` on the next line.
3. Exact console output:
   ```text
   First line
   Second line
   ```

> **Watch out:** Forgetting a semicolon `;` at the end of a `print(...)` call stops your program from compiling. Also make sure your opening and closing quotes match (`'...'` or `"..."`).

<!-- page -->

## Key Points

- Every standalone Dart program starts in `void main() { ... }`.
- `print(...)` writes one line of output to the console.
- Wrap text in single or double quotes, and end every statement with `;`.

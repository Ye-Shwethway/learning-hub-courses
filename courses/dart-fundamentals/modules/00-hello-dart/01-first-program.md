# Your First Dart Program

Dart is a compiled, type-safe language built for fast apps across desktop,
mobile, and the web. When you run a `.dart` file during development, the
**Dart SDK** executes it on the **Dart Virtual Machine (VM)** so you get quick
feedback while you learn.

## Every program starts at `main()`

A runnable Dart program needs a top-level function named `main`:

```dart
void main() {
  print('Hello, Dart!');
}
```

Here is what each piece does:

- `void` means the function does not return a value.
- `main()` is the entry point the Dart VM looks for first.
- `{ ... }` encloses the block of statements that belong to `main`.
- `print(...)` writes a line of text to the output console.
- `;` ends every statement in Dart.

## Running multiple statements

Statements inside `main()` execute in order from top to bottom:

```dart
void main() {
  print('Step 1: Write code');
  print('Step 2: Run it');
}
```

## Key points

- Every executable Dart program starts running in `void main()`.
- Statements end with a semicolon (`;`).
- `print()` outputs one line of text to the console.

# Comments & Console Output

Comments are notes for humans that the Dart compiler completely ignores. They
help explain *why* a piece of code exists or let you temporarily disable a line
while debugging.

## Single-line comments (`//`)

Anything after `//` on the same line is ignored:

```dart
void main() {
  // This line will not run.
  print('Active line'); // Trailing comment
}
```

## Multi-line comments (`/* ... */`)

Wrap several lines between `/*` and `*/`:

```dart
/*
  This entire block is ignored
  by the Dart compiler.
*/
```

## Documentation comments (`///`)

Triple-slash comments (`///`) attach structured documentation to functions and
classes. Tools like `dart doc` and IDE hover tooltips read them directly:

```dart
/// Prints a short status banner to the console.
void showBanner() {
  print('--- Status: OK ---');
}
```

## Key points

- Use `//` for short single-line notes.
- Use `/* ... */` for multi-line block comments.
- Use `///` for documentation comments on functions, variables, and classes.

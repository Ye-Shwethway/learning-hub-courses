# String Immutability, Multi-line & Unicode

In normal Dart strings, backslashes start escape sequences (`\n` for newline, `\t` for tab). When writing Windows file paths or regular expressions, prefix the string with **`r`** to create a **raw string** where every character is treated literally:

```dart
void main() {
  var path = r'C:\dart\bin';
  print(path);
}
```

### Trace

1. Because of the leading `r`, `\d` and `\b` are NOT interpreted as escape codes.
2. `print(path)` outputs `C:\dart\bin` verbatim.

> **Watch out:** Raw strings also disable `$variable` interpolation — `r'Hello $name'` prints the literal text `Hello $name`.

<!-- page -->

## Multi-Line Strings and Unicode

Wrap text in triple quotes (`''' ... '''`) to span multiple lines without `\n`. Dart strings store UTF-16 code units, so emoji and international scripts work natively (`'🎯'.runes`).

```dart
String formatBadge(String role, String name) {
  return '[${role.trim().toUpperCase()}] ${name.trim()}';
}
```

### Trace

1. `formatBadge('admin', '  Su  ')` trims `'admin'` -> `'ADMIN'` and trims `'  Su  '` -> `'Su'`.
2. Returns `'[ADMIN] Su'`.

<!-- page -->

## Key Points

- Prefix a string with `r'...'` for raw strings (no escape processing or interpolation).
- Use triple quotes `'''...'''` for multi-line text.
- Strings are immutable; chain `.trim()` and `.toUpperCase()` cleanly.

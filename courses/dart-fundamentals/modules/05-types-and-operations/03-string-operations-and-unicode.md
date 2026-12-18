# String Immutability, Multi-line & Unicode

You already know basic string interpolation from earlier. Here we look deeper
at how Dart stores strings and the tools it gives you for multi-line and raw
text.

## Strings are immutable

Once created, a `String` never changes in place. Methods like `.trim()`,
`.toUpperCase()`, or concatenation (`+`) always return a **new** `String`:

```dart
var raw = '  dart  ';
var clean = raw.trim().toUpperCase(); // 'DART'
```

## Multi-line and raw strings

- Wrap text in triple quotes (`'''...'''` or `"""..."""`) to preserve line
  breaks naturally.
- Prefix a string with `r` (`r'...'`) to create a **raw string** where
  backslashes (`\`) and `$` are kept literally instead of treated as escapes or
  interpolations — very handy for Windows file paths and regular expressions:

```dart
var path = r'C:\dart\bin';
```

## Unicode, code units, and runes

Dart strings are sequences of **UTF-16 code units** (`string.codeUnits`).
Because some Unicode symbols (like emoji) take two UTF-16 code units, Dart
also exposes `string.runes` to iterate over full Unicode **code points**.

## Key points

- Strings are immutable; string methods always produce a new string.
- Use `r'...'` when backslashes or `$` should be treated literally.
- `codeUnits` are UTF-16 units; `runes` are Unicode code points.

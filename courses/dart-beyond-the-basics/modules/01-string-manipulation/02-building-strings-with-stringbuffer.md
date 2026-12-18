# Building Strings Efficiently with StringBuffer

Because strings are immutable, concatenating inside a loop with `+=` allocates a brand-new string on every iteration:

```dart
var result = '';
for (var i = 0; i < 1000; i++) {
  result += '$i,'; // Copies the growing string on every pass!
}
```

## Using `StringBuffer`

`StringBuffer` accumulates pieces internally and only allocates the final `String` once when you call `toString()`:

```dart
final buffer = StringBuffer();
for (var i = 1; i <= 5; i++) {
  buffer.write(i);
  if (i < 5) buffer.write(', ');
}
print(buffer.toString()); // 1, 2, 3, 4, 5
```

Useful methods on `StringBuffer`:
- `write(Object? obj)` appends text with no newline.
- `writeln([Object? obj = ''])` appends text followed by `\n`.
- `writeAll(Iterable objects, [String separator = ''])` writes every element separated by `separator`.
- `clear()` resets the buffer for reuse.

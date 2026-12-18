# Extension Syntax on `String` & `int`

Extension methods let you add new methods, getters, and operators to existing types — including built-in SDK types like `String` and `int` — without subclassing or modifying the original library.

```dart
extension DurationHelpers on int {
  Duration get minutes => Duration(minutes: this);
  Duration get seconds => Duration(seconds: this);
}

final breakTime = 5.minutes; // Duration(minutes: 5)
```

Inside an extension, `this` refers to the receiver instance. Give extensions meaningful names whenever they will be imported from other files (unnamed extensions are private to their own file).

## Transforming Strings

```dart
extension CaesarCipher on String {
  String shifted(int offset) {
    final buf = StringBuffer();
    for (final code in runes) {
      buf.writeCharCode(code + offset);
    }
    return buf.toString();
  }
}
```

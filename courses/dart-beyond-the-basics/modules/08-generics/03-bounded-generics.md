# Generics of a Specified Subtype (`extends`)

Unbounded `<T>` only lets you call `Object?` members on `T`. When your generic code needs comparisons (`compareTo`) or arithmetic (`+`), constrain `T` with `extends`:

```dart
T maxOf<T extends Comparable<dynamic>>(T a, T b) {
  return a.compareTo(b) >= 0 ? a : b;
}

print(maxOf(4, 9));           // 9
print(maxOf('pear', 'fig'));  // 'pear'
```

Note why `Comparable<dynamic>` is used here: in Dart, `int` implements `Comparable<num>` rather than `Comparable<int>`, so `Comparable<dynamic>` lets your generic function accept `int`, `double`, and `String` alike.

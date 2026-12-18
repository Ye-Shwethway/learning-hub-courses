# Enums Implementing Interfaces & Operators

Enhanced enums can also `implements` interfaces, apply `mixin`s, and define custom operators — for instance, cycling through days of the week with `+`:

```dart
enum Day implements Comparable<Day> {
  monday, tuesday, wednesday, thursday, friday, saturday, sunday;

  Day operator +(int days) {
    final nextIndex = (index + days) % Day.values.length;
    return Day.values[nextIndex];
  }

  @override
  int compareTo(Day other) => index.compareTo(other.index);
}
```

# Lists & Maps

Programs rarely work with one value at a time. **Collections** hold many
values together. The two you will use constantly are `List` and `Map`.

## Lists — ordered values

A list keeps values in order, starting at index **0**:

```dart
var fruits = ['apple', 'banana', 'cherry'];
fruits[0];        // 'apple'
fruits[1];        // 'banana'
fruits.length;    // 3
fruits.first;     // 'apple'
fruits.last;      // 'cherry'
```

Lists can change:

```dart
fruits.add('date');      // ['apple', 'banana', 'cherry', 'date']
fruits.remove('banana'); // ['apple', 'cherry', 'date']
```

Loop over a list with `for-in`:

```dart
for (var fruit in fruits) {
  print(fruit);
}
```

## Maps — key/value pairs

A map connects **keys** to **values**, like a dictionary:

```dart
var scores = {'Aung': 90, 'May': 85};
scores['Aung'];     // 90
scores['May'] = 88; // update a value
scores['Zaw'] = 70; // add a new pair
scores.containsKey('May'); // true
scores.keys;        // (Aung, May, Zaw)
scores.values;      // (90, 88, 70)
```

Looking up a missing key gives `null` — it does not crash:

```dart
print(scores['Nobody']); // null
```

## Key points

- List indexes start at 0. `first` and `last` are shortcuts.
- A map lookup returns the value for a key, or `null` if absent.
- `for (var item in list)` visits every element in order.

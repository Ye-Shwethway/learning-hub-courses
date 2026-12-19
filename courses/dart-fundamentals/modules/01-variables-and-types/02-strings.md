# Working with Strings

A `String` in Dart comes with built-in methods to inspect and transform text. Because strings are **immutable**, methods like `.toUpperCase()`, `.toLowerCase()`, and `.trim()` never mutate the original string — they return a **new** string.

```dart
void main() {
  var raw = '  hello dart  ';
  var clean = raw.trim().toUpperCase();
  print(clean);
  print(raw.length);
}
```

### Trace

1. `raw` holds `'  hello dart  '` (14 characters including spaces).
2. `raw.trim()` returns `'hello dart'` (leading and trailing spaces removed).
3. `.toUpperCase()` converts that to `'HELLO DART'` and stores it in `clean`.
4. Line 4 prints `HELLO DART`; line 5 prints `14` because `raw` itself was unchanged.

<!-- page -->

## Splitting Strings & Indexing Pieces (Collections Preview)

Calling `.split(' ')` breaks a string wherever a space occurs and returns a **list** of pieces (we will cover lists in full in Module 02: Collections). Right now, you only need two list tools:

- **`[0]`** picks the **first** piece (Dart counts from `0`, not `1`).
- **`.length`** counts how many pieces are in the list.

```dart
void main() {
  var sentence = 'dart is really fun';
  var words = sentence.split(' ');
  print(words[0]);
  print(words.length);
}
```

### Trace

1. `sentence.split(' ')` creates the list `['dart', 'is', 'really', 'fun']`.
2. `words[0]` reads index `0` -> prints `dart`.
3. `words.length` counts the 4 pieces -> prints `4`.

> **Watch out:** Indexing starts at `0`, so the first word is `words[0]`, not `words[1]`. Calling `trim()` before `split(' ')` prevents leading spaces from creating an empty `''` at index `0`.

<!-- page -->

## Key Points

- String methods (`.trim()`, `.toUpperCase()`, `.toLowerCase()`) return new strings without modifying the original.
- `.split(' ')` breaks a sentence into a list of words.
- Use `[0]` for the first word and `.length` for the word count.

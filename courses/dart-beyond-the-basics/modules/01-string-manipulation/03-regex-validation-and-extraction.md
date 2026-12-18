# String Validation & Extracting Text with RegExp

Simple checks like `startsWith`, `endsWith`, and `contains` cover literal substrings. When you need pattern matching — validating formats or pulling structured pieces out of text — Dart provides `RegExp`.

## Raw Strings for Regular Expressions

Always prefix regex patterns with `r` (raw string) so backslashes are not interpreted by Dart string escapes:

```dart
final digitsOnly = RegExp(r'^[0-9]+$');
print(digitsOnly.hasMatch('42'));   // true
print(digitsOnly.hasMatch('42a'));  // false
```

Common building blocks:
- `^` and `$` anchor to the start and end of the string.
- `\d` matches a digit, `\w` matches a word character, `\s` matches whitespace.
- `+` means one or more, `*` means zero or more, `?` means optional, `{n,m}` specifies a count range.

## Extracting Matches & Capture Groups

- `firstMatch(input)` returns the first `RegExpMatch?`.
- `allMatches(input)` returns an `Iterable<RegExpMatch>` of every match.
- Parentheses `(...)` define capture groups accessed via `match.group(1)`, `match.group(2)`, etc. (`group(0)` is the entire match).

```dart
final pattern = RegExp(r'([a-z]+)=(\d+)');
for (final m in pattern.allMatches('a=10 b=25')) {
  print('${m.group(1)} -> ${m.group(2)}');
}
```

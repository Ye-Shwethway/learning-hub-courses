# Writing Custom Exception Classes

For domain-specific validation failures, create your own class that `implements Exception`:

```dart
class ShortPasswordException implements Exception {
  const ShortPasswordException(this.message);
  final String message;

  @override
  String toString() => 'ShortPasswordException: $message';
}

void validatePassword(String password) {
  if (password.length < 8) {
    throw const ShortPasswordException('Password must be at least 8 characters.');
  }
}
```

Callers can then write `on ShortPasswordException catch (e)` and react specifically to that failure mode.

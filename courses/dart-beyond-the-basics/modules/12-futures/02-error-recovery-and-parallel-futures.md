# Handling Future Errors & Parallel `Future.wait`

When two or more async operations do not depend on each other, awaiting them one-by-one wastes time. `Future.wait` runs them concurrently and collects their results in order:

```dart
final results = await Future.wait([
  fetchWeather(),
  fetchNews(),
]);
```

## Fallback Recovery

Wrap an awaited `Future` in `try`/`catch` (or use `.catchError(...)`) to return a safe fallback when a remote request fails.

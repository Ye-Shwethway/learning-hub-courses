# Return Values, Dictionaries & `None`

Functions can return any Python object — strings, tuples, lists, or **dictionaries**. If a function reaches the end without running a `return` statement, Python implicitly returns **`None`**.

## Optional Parameters With `None` or `''`

Use `tracks=None` as a sentinel for an optional field, and test `if tracks is not None:` (not `if tracks:`, because `0` tracks would be falsy!):

```python
def make_album(artist, title, tracks=None):
    album = {'artist': artist.title(), 'title': title.title()}
    if tracks is not None:
        album['tracks'] = tracks
    return album

print(make_album('miles davis', 'kind of blue'))
print(make_album('miles davis', 'kind of blue', tracks=5))
```

### Trace

1. First call: `tracks` is `None` -> `'tracks'` key is omitted -> prints `{'artist': 'Miles Davis', 'title': 'Kind Of Blue'}`.
2. Second call: `tracks is not None` is `True` -> adds `'tracks': 5` -> prints `{'artist': 'Miles Davis', 'title': 'Kind Of Blue', 'tracks': 5}`.

> **Watch out:** Always test `is None` / `is not None` (never `== None`). And remember: a function without `return` silently returns `None`.

<!-- page -->

## Key Points

- Functions can return dicts, lists, tuples, or `None`.
- Reaching the end of a function without `return` implicitly returns `None`.
- Check optional `None` parameters with `if x is not None:`.

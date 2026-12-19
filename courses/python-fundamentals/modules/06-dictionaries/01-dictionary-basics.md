# Working with Dictionaries & `get()`

A **dictionary** maps unique keys to values using curly braces `{key: value}`:

```python
alien = {"color": "green", "points": 5}
alien["x_position"] = 0       # add new key-value pair
alien["color"] = "yellow"     # update existing value
del alien["points"]           # remove key-value pair
```

## Safe Lookups with `.get()`

Indexing a missing key (`alien["speed"]`) raises `KeyError`. Use `.get(key, default)` to return a safe fallback instead:

```python
speed = alien.get("speed", "medium")
```

# Creating & Indexing Lists

A **list** is an ordered, mutable collection of items enclosed in square brackets:

```python
bicycles = ["trek", "cannondale", "redline", "specialized"]
print(bicycles[0])   # 'trek' (first item, index 0)
print(bicycles[-1])  # 'specialized' (last item)
```

## Negative Indexing & IndexError

Python lets you count from the end of a list using negative indices (`-1` is the last element, `-2` is second-to-last). Requesting an index outside the list's bounds raises an `IndexError` — always check `if items:` before indexing a list that might be empty.

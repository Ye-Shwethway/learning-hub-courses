# Looping Through Lists & Indentation

A `for` loop runs an indented block once for each item in a list:

```python
magicians = ["alice", "david", "carolina"]
for magician in magicians:
    print(f"{magician.title()}, great trick!")
print("Thank you, everyone!")
```

## Indentation Defines Scope

In Python, indentation (4 spaces per level) replaces curly braces `{}`. Lines indented under the `for` header execute on every iteration; the first unindented line runs once after the loop finishes.

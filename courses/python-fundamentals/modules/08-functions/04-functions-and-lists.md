# Passing & Protecting Lists in Functions

When you pass a list to a function, the function receives a reference to that list — so calling `.pop()` or `.append()` inside the function **mutates the caller's original list**.

To protect the caller's list, either:
- Pass a slice copy at the call site: `process(items[:])`, or
- Copy inside the function (`working = list(items)`) and return a new list.

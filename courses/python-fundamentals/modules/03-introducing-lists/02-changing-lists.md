# Modifying, Adding & Removing Elements

Lists are dynamic — you can update, grow, and shrink them in place:

- **Replace:** `items[0] = "new"`
- **Append to end:** `items.append("tail")`
- **Insert at index:** `items.insert(0, "head")`
- **Remove by index and return it:** `last = items.pop()` or `first = items.pop(0)`
- **Delete by index without returning:** `del items[1]`
- **Remove first matching value:** `items.remove("stale")`

# Storing Functions in Modules

As programs grow, you organize reusable functions into separate `.py` files called **modules** (and reuse Python's rich built-in **standard library**, like `math`).

## Three Clean Import Forms

1. **Whole module:** `import math` -> call `math.sqrt(16)`
2. **Specific function:** `from math import sqrt` -> call `sqrt(16)` directly
3. **Aliased import (`as`):** `from math import sqrt as s` or `import math as m` -> avoids name clashes or shortens long module names.

```python
import math
from math import sqrt as s

print(math.floor(3.9))
print(s(25))
```

### Trace

1. `math.floor(3.9)` rounds down to `3` -> prints `3`.
2. `s(25)` calls the aliased `math.sqrt(25)` -> prints `5.0`.

> **Watch out:** Avoid wildcard imports (`from math import *`) — they dump dozens of unknown names into your file and can silently overwrite your own variables or functions!

<!-- page -->

## Key Points

- `import mod` keeps every call namespaced (`mod.fn()`).
- `from mod import fn` imports specific names cleanly.
- Use `as` to alias a module or function (`from math import sqrt as s`).

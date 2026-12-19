# Importing Classes & The `random` Module

Just like functions, classes can be imported cleanly by name (`from car import Car, ElectricCar`) without polluting your namespace via `import *`.

## Deterministic Randomness With `random.Random(seed)`

Python's built-in `random` module provides `random.Random(seed)` — a private, **reproducible** random generator whose sequence is identical every time you pass the same `seed`:

- **`rng.randint(1, 6)`** returns an integer between `1` and `6` **inclusive**.
- **`rng.choice(items)`** picks one item from `items`.
- **`rng.sample(pool, k)`** picks **`k` unique items** from `pool` without replacement (no duplicates!).

```python
import random

rng = random.Random(0)
rolls = [rng.randint(1, 6) for _ in range(3)]
picks = rng.sample(['A', 'B', 'C', 'D', 'E'], 2)
print(rolls)
print(picks)
```

### Trace

1. `random.Random(0)` seeds a local generator so results are 100% repeatable.
2. `[rng.randint(1, 6) for _ in range(3)]` rolls three 6-sided dice (`[4, 4, 1]`).
3. `rng.sample(..., 2)` draws 2 distinct letters without repeating any letter.

> **Watch out:** Unlike `range(1, 6)` (which stops at `5`), `randint(1, 6)` **includes both endpoints** (`1` and `6`). And `rng.sample(pool, k)` raises `ValueError` if `k > len(pool)`.

<!-- page -->

## Key Points

- Import specific classes cleanly with `from car import Car, ElectricCar` (avoid `import *`).
- Use `rng = random.Random(seed)` for reproducible randomness.
- Use `rng.randint(a, b)` for inclusive integers, `rng.choice(seq)` for one pick, and `rng.sample(pool, k)` for `k` unique picks.

# Importing Classes & the Standard Library

As programs grow, split classes into dedicated modules (`from car import Car, ElectricCar`).

Python also ships with a rich **standard library** — no external packages needed! For example, `random` provides deterministic-when-seeded randomness:

```python
import random

rng = random.Random(42)
roll = rng.randint(1, 6)
winner = rng.choice(["ada", "bob", "cara"])
```

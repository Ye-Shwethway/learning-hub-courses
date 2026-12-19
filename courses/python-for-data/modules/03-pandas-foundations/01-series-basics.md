# Pandas `Series`, Labels & Alignment

A pandas `Series` is a 1D labelled array — like a NumPy array paired with an explicit **index** of labels:

```python
import pandas as pd

temps = pd.Series([31, 29, 33], index=["Mon", "Tue", "Wed"], name="celsius")
temps["Tue"]     # 29 (label lookup)
temps.mean()     # 31.0
```

When you add two `Series`, pandas aligns them **by index label**, not just by position!

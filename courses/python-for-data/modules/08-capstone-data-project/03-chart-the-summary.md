# Capstone Part 3: Chart & Report the Summary

The final step of any reproducible data workflow — **Load → Clean → Filter & Group → Plot & Report** — turns your summary DataFrame into both a saved chart and a concise console report.

## Worked Mini-Example: Chart & Report

```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

summary = pd.DataFrame({'branch': ['North', 'South'], 'total_revenue': [150.5, 99.5]})
fig, ax = plt.subplots()
ax.bar(summary['branch'], summary['total_revenue'])
ax.set_title('Revenue by Branch')
ax.set_xlabel('Branch')
ax.set_ylabel('Revenue (USD)')
fig.savefig('branch_summary.png')
plt.close(fig)

top_idx = summary['total_revenue'].idxmax()
print(f"Top branch: {summary.loc[top_idx, 'branch']}")
print(f"Total revenue: {summary['total_revenue'].sum():.2f}")
```

### Trace

1. `ax.bar` draws two labeled bars (`North: 150.5`, `South: 99.5`) and saves `'branch_summary.png'`.
2. `idxmax()` finds row `0` (`'North'`), and `.sum()` formats `250.00` to two decimals -> prints:
   ```text
   Top branch: North
   Total revenue: 250.00
   ```

<!-- page -->

## Key Points

- Follow the reproducible order: **Load → Clean → Filter & Group → Plot & Save**.
- Format currency totals with `:.2f` for crisp, deterministic console reports.

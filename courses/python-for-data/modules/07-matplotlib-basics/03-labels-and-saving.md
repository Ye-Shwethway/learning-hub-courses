# Titles, Axis Labels, Legends & `savefig()`

An unlabeled chart is a puzzle. Always add a title, axis labels, and (when plotting multiple series) a legend before saving to disk:

```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed']
fig, ax = plt.subplots()
ax.plot(days, [10, 14, 12], label='Online')
ax.plot(days, [8, 9, 15], label='In-Store')
ax.set_title('Weekly Sales')
ax.set_xlabel('Day')
ax.set_ylabel('Orders')
ax.legend()
fig.savefig('weekly.png', bbox_inches='tight')
plt.close(fig)
```

### Trace

1. Passing `label='Online'` and `label='In-Store'` registers both series names so `ax.legend()` displays them automatically.
2. `ax.set_title`, `ax.set_xlabel`, and `ax.set_ylabel` label the chart clearly.
3. `fig.savefig('weekly.png', bbox_inches='tight')` writes the PNG cleanly without clipping labels.
4. `plt.close(fig)` frees the figure's memory when you are done generating charts in a script or loop.

> **Watch out:** Calling `ax.legend()` without passing `label='...'` to `ax.plot(...)` produces an empty legend warning. And in scripts that build many charts, forgetting `plt.close(fig)` leaks memory!

<!-- page -->

## Key Points

- Label every chart with `ax.set_title(...)`, `ax.set_xlabel(...)`, `ax.set_ylabel(...)`, and `ax.legend()`.
- Export images with `fig.savefig(path, bbox_inches='tight')` and free memory afterwards with `plt.close(fig)`.

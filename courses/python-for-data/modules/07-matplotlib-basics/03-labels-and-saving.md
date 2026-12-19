# Titles, Axis Labels, Legends & `savefig()`

An unlabelled chart communicates nothing. Always set a clear title, axis labels, and legend (when plotting multiple series), then save cleanly to disk:

```python
ax.set_title("Daily Revenue")
ax.set_xlabel("Day")
ax.set_ylabel("USD")
ax.legend()
fig.savefig("daily_revenue.png", bbox_inches="tight")
plt.close(fig)
```

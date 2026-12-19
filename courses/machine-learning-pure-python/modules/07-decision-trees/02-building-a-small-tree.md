# Building a Recursive Decision Tree

A tiny decision tree can be represented as plain nested Python dictionaries:

- **Leaf node**: `{"leaf": True, "label": 1}`
- **Split node**: `{"leaf": False, "feature": 0, "threshold": 2.5, "left": ..., "right": ...}`

Stopping rules prevent infinite recursion:
1. All labels in the node are identical (pure!).
2. Current `depth >= max_depth`.
3. No split separates the rows into two non-empty sides.

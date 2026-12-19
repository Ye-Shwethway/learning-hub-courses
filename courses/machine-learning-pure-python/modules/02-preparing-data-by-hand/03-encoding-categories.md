# Label Encoding & One-Hot Encoding by Hand

Most ML algorithms operate on numbers, not strings like `"north"` or `"red"`.

- **Label encoding** assigns each category an integer (`{"low": 0, "med": 1, "high": 2}`) — great for **ordered** categories or target labels `y`.
- **One-hot encoding** creates one binary `0/1` column per category (`"red" -> [1, 0, 0]`, `"blue" -> [0, 1, 0]`) — essential for **unordered** features so the model does not falsely assume `"green" > "blue"`.

# Priors, Conditionals & Laplace Smoothing

**Naive Bayes** applies Bayes' rule to classification under one simplifying assumption: features are **conditionally independent** given the class label `c`. That turns a joint probability into a simple product of per-feature probabilities:

```text
score(c | x) = P(c) * P(x_0 | c) * P(x_1 | c) * ...
```

- **Class prior `P(c)`:** `count(c) / len(y)` — how common class `c` is overall.
- **Laplace-smoothed conditional `P(x_j = v | c)`:**

```text
P(v | c) = (matches + 1) / (class_count + num_possible_values)
```

Adding `1` to the numerator and `num_possible_values` to the denominator is called **Laplace smoothing**.

<!-- page -->

## Worked Hand-Trace: Spam vs Ham Probability Products

Suppose 6 emails have 2 binary features (`has_free` in `{0,1}`, `has_link` in `{0,1}`, so `num_possible_values = 2`) and labels `y = ['spam', 'spam', 'spam', 'ham', 'ham', 'ham']`:

- `has_free`: `[1, 1, 0,  0, 0, 0]` (`spam`: 2 ones, 1 zero; `ham`: 0 ones, 3 zeros)
- `has_link`: `[1, 0, 1,  1, 0, 0]` (`spam`: 2 ones, 1 zero; `ham`: 1 one, 2 zeros)

Classify a new email with `has_free = 1, has_link = 1`:

1. **Priors:** `P(spam) = 3/6 = 0.5`, `P(ham) = 3/6 = 0.5`.
2. **Smoothed conditionals (`class_count + 2 = 5`):**
   - For `spam`: `P(free=1 | spam) = (2 + 1) / 5 = 0.60`, `P(link=1 | spam) = (2 + 1) / 5 = 0.60`
     -> `score(spam) = 0.5 * 0.60 * 0.60 = 0.180`
   - For `ham`: `P(free=1 | ham) = (0 + 1) / 5 = 0.20`, `P(link=1 | ham) = (1 + 1) / 5 = 0.40`
     -> `score(ham) = 0.5 * 0.20 * 0.40 = 0.040`
3. **Decision:** `0.180 > 0.040` -> predict **`'spam'`**.

```python
from collections import Counter

def class_priors(y):
    n = len(y)
    return {cls: count / n for cls, count in Counter(y).items()}

def smoothed_prob(feature_vals, y, target_class, value, num_possible_values):
    class_count = sum(1 for yi in y if yi == target_class)
    matches = sum(1 for fv, yi in zip(feature_vals, y) if yi == target_class and fv == value)
    return (matches + 1) / (class_count + num_possible_values)

y = ["spam", "spam", "spam", "ham", "ham", "ham"]
has_free = [1, 1, 0, 0, 0, 0]
has_link = [1, 0, 1, 1, 0, 0]
priors = class_priors(y)
spam_score = priors["spam"] * smoothed_prob(has_free, y, "spam", 1, 2) * smoothed_prob(has_link, y, "spam", 1, 2)
ham_score = priors["ham"] * smoothed_prob(has_free, y, "ham", 1, 2) * smoothed_prob(has_link, y, "ham", 1, 2)
print(round(spam_score, 4), round(ham_score, 4))  # 0.18 0.04
```

<!-- page -->

## The Zero-Frequency Trap

**Watch out:**
- **Without Laplace smoothing:** Notice `has_free = 1` appeared `0` times in `ham`. Without `+ 1`, `P(free=1 | ham) = 0 / 3 = 0.0`, which multiplies the entire `ham` score to **`0.0`** no matter how strong all other features are! Laplace smoothing prevents any single unseen feature value from wiping out a class.

## Key Points
- Naive Bayes combines class priors `P(c)` with per-feature conditionals `P(x_j | c)`.
- Laplace smoothing `(matches + 1) / (class_count + K)` eliminates zero-probability wipeouts.
- Even when features are not truly independent, Naive Bayes is fast and surprisingly effective on text and tabular baselines.

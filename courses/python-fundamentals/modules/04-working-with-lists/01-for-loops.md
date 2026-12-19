# Looping With `for` & Indentation

A `for` loop visits every item in a list one at a time. The header ends with a colon `:`, and **indentation** (4 spaces) defines which lines belong inside the loop:

```python
pizzas = ['margherita', 'pepperoni']
for pizza in pizzas:
    print(f'I like {pizza}.')
print('All pizzas listed.')
```

### Trace

1. Pass 1: `pizza = 'margherita'` -> prints `I like margherita.`.
2. Pass 2: `pizza = 'pepperoni'` -> prints `I like pepperoni.`.
3. No items remain -> exits the loop and runs the unindented line once: `All pizzas listed.`.

> **Watch out:** Indenting `'All pizzas listed.'` by 4 spaces puts it *inside* the loop so it prints after every pizza instead of once at the end. And forgetting the trailing `:` on `for pizza in pizzas:` raises a `SyntaxError`.

<!-- page -->

## Building a New List Inside a Loop

A classic pattern starts with an empty list `result = []` and appends one formatted value per iteration:

```python
def announce(names):
    out = []
    for name in names:
        out.append(f'Player: {name.title()}')
    return out
```

### Trace

1. `announce(['ada', 'lin'])` starts with `out = []`.
2. Pass 1 appends `'Player: Ada'`; Pass 2 appends `'Player: Lin'`.
3. Returns `['Player: Ada', 'Player: Lin']`.

<!-- page -->

## Key Points

- Every `for item in items:` header ends with `:` and indents its body by 4 spaces.
- Unindented code after the loop runs **once** after all iterations finish.

# How Exercises Work: Writing a Function

In this course you will meet two kinds of coding exercises:

1. **Script exercises** — you write top-level lines that call `print(...)` and the grader checks the console output.
2. **Function exercises** — the starter code gives you a `def ...:` header, and the grader imports your file and calls your function with several test inputs.

Because you will write function exercises starting in Module 02 (long before our full Functions chapter in Module 08), here is the minimal function toolkit you need right now.

<!-- page -->

## Anatomy of a Minimal Function (`def` + `return`)

A Python function starts with `def`, its name, parameters in parentheses `(...)`, and a colon `:`. Every line inside the function is **indented by 4 spaces**. Use `return` to hand the answer back to the caller:

```python
def double_value(n):
    return n * 2
```

### Trace

Suppose the grader calls `double_value(7)`:
1. Parameter `n` receives `7`.
2. `n * 2` evaluates to `14`.
3. `return 14` exits the function and hands `14` back to the grader.

> **Watch out:** `print(14)` displays text on screen and returns `None`; `return 14` hands the value `14` to the grader. In function exercises, always **`return`** your result!

<!-- page -->

## Three Tiny Previews Used in Early Exercises

Early exercises occasionally use three simple Python conveniences (each taught in full in its own later module):

1. **Returning two values as a tuple** *(preview of Module 04)*: separate values with a comma inside parentheses: `return (b, a)`.
2. **Returning `None`** *(preview of Module 08)*: `None` means "no value / nothing there" — write `return None` when an exercise asks for it.
3. **A parameter with a fallback value** *(preview of Module 08)*: `def greet(name, fallback='guest'):` uses `'guest'` automatically whenever the caller omits the second argument.

```python
def pair_and_fallback(x, fallback='empty'):
    return (x, fallback)
```

### Trace

1. `pair_and_fallback(5)` uses the default `fallback='empty'` and returns `(5, 'empty')`.
2. `pair_and_fallback(5, 'ok')` overrides `fallback` and returns `(5, 'ok')`.

<!-- page -->

## Key Points

- Define functions with `def name(params):`, indent the body by 4 spaces, and hand results back with `return`.
- Never substitute `print(...)` for `return` in a function exercise.
- Return multiple values as `(a, b)`, return `None` for "nothing there", and keep any `param=default` fallback already provided in the starter header.

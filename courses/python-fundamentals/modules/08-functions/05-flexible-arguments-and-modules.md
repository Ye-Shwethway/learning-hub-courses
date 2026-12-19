# `*args`, `**kwargs` & Organizing Modules

When a function does not know ahead of time how many arguments callers will pass:

- **`*args`** collects extra positional arguments into a **tuple**:
  ```python
  def make_pizza(size, *toppings):
      return f"{size}-inch: {', '.join(toppings)}"
  ```
- **`**kwargs`** collects extra keyword arguments into a **dictionary**:
  ```python
  def build_profile(first, last, **info):
      info["first"] = first
      info["last"] = last
      return info
  ```

## Importing Functions From Modules

Move reusable functions into separate `.py` files (modules) and import them with `import pizza`, `from pizza import make_pizza`, or aliased `from pizza import make_pizza as mp`.

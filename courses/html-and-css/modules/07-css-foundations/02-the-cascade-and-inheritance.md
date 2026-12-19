# The Cascade, Specificity, and Inheritance

When two CSS rules target the same element and set the same property, the browser resolves the conflict using two rules:
1. **Specificity** — count `(IDs, classes, elements)`:
   - `#banner` = `(1, 0, 0)` (beats any number of classes!)
   - `.card p` = `(0, 1, 1)` (beats `.note` `(0, 1, 0)` and `p` `(0, 0, 1)`)
   - `p` = `(0, 0, 1)`
2. **Source order (the cascade)** — if specificity is tied, the **later rule wins**.

**Inheritance:** text properties (`color`, `font-family`, `line-height`) set on `body` automatically flow down to child `<p>` and `<li>` elements. Box properties (`border`, `padding`, `margin`) do **not** inherit.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Cascade Demo</title></head>
<body>
  <p class="lead" id="intro">Clinic opens at 8:00 AM.</p>
</body>
</html>
```

```css
body {
  font-family: Arial, sans-serif;   /* inherited by <p> */
  color: #334155;                   /* overridden below */
}
#intro { color: #0369a1; }          /* specificity (1,0,0) — WINS! */
.lead  { color: #b91c1c; }          /* specificity (0,1,0) */
p      { color: #15803d; }          /* specificity (0,0,1) */
```

**What the browser renders (in reading order):**
- Even though `.lead` and `p` appear *after* `#intro`, `#intro` has higher specificity `(1,0,0)`, so *Clinic opens at 8:00 AM.* renders in **blue (`#0369a1`)** using the inherited Arial font.

<!-- page -->

## Specificity War Traps

**Watch out:**
- **Styling with `#id` selectors and fighting them with `!important`:**
```css
/* BROKEN HABIT: escalating specificity wars */
#sidebar p { color: gray; }
.urgent { color: red !important; }
```
Keep specificity flat and predictable by styling with **single `.class` selectors** and reserving `#id` for fragment links and form labels.

## Key Points
- Specificity ranks `#id` `(1,0,0)` > `.class` `(0,1,0)` > `element` `(0,0,1)`; ties go to the later rule.
- Text properties (`color`, `font-family`) inherit from parent to child; box properties (`border`, `margin`, `padding`) do not.
- Avoid `#id` styling and `!important` so your stylesheet stays easy to override cleanly.

# Unordered, Ordered, and Definition Lists

HTML offers three distinct list structures:
1. **Unordered list (`<ul>`):** bulleted items (`<li>`) where order does not matter (e.g. a checklist of supplies).
2. **Ordered list (`<ol>`):** numbered items (`<li>`) where sequence matters (e.g. step-by-step triage instructions).
3. **Definition list (`<dl>`):** pairs of terms (**`<dt>`**) and descriptions (**`<dd>`**), ideal for glossaries or key-value specs.

To **nest** a sublist inside a list, place the inner `<ul>` or `<ol>` **inside an `<li>`** — never directly between two `<li>` tags!

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>First Aid Kit</title>
</head>
<body>
  <h1>First Aid Kit</h1>
  <ul>
    <li>Bandages
      <ul>
        <li>Adhesive strips</li>
        <li>Gauze rolls</li>
      </ul>
    </li>
    <li>Antiseptic wipes</li>
  </ul>
  <dl>
    <dt>Triage</dt>
    <dd>Sorting patients by urgency of care.</dd>
  </dl>
</body>
</html>
```

**What the browser renders (in reading order):**
- **First Aid Kit** (`<h1>`).
- Bullet 1: `Bandages`, with two indented hollow-circle sub-bullets (`Adhesive strips`, `Gauze rolls`).
- Bullet 2: `Antiseptic wipes`.
- Below the list, the term **Triage** flush left, followed on the next line by its indented definition *Sorting patients by urgency of care.*

<!-- page -->

## List Nesting Trap

**Watch out:**
- **Placing a nested `<ul>` directly inside `<ul>` instead of inside `<li>`:**
```html
<!-- BROKEN: <ul> is a direct child of <ul> -->
<ul>
  <li>Bandages</li>
  <ul><li>Gauze</li></ul>
</ul>
<!-- RIGHT: nested <ul> lives inside the parent <li> -->
<ul>
  <li>Bandages
    <ul><li>Gauze</li></ul>
  </li>
</ul>
```
Only `<li>` elements may be direct children of `<ul>` or `<ol>`.

## Key Points
- Use `<ul>` for bulleted lists, `<ol>` for numbered steps, and `<dl>` (`<dt>` + `<dd>`) for term/definition pairs.
- Direct children of `<ul>` and `<ol>` must always be `<li>` elements.
- Nest sublists **inside** the parent `<li>` before its closing `</li>`.

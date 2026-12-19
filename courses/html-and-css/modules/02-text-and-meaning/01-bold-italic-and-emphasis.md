# Bold, Italic, and Semantic Emphasis

Inline elements mark words *inside* a paragraph without starting a new line. HTML distinguishes **visual style** from **semantic meaning**:

- **`<strong>`** — **strong importance or urgency** (e.g. a medical warning). Browsers render it bold, and screen readers announce it with urgency.
- **`<em>`** — *stressed emphasis* that changes the meaning of a sentence ("Take *one* tablet, not two"). Browsers render it italic.
- **`<b>`** and **`<i>`** — draw attention visually (like a keyword or a Latin species name *Homo sapiens*) without extra semantic urgency.
- **`<sup>`** and **`<sub>`** — superscript (`10<sup>th</sup>`, `m<sup>2</sup>`) and subscript (`H<sub>2</sub>O`, `CO<sub>2</sub>`).

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Dosage Instructions</title>
</head>
<body>
  <h1>Dosage Instructions</h1>
  <p><strong>Warning:</strong> Take <em>one</em> tablet with H<sub>2</sub>O after meals.</p>
  <p>Follow-up visit on May 4<sup>th</sup>.</p>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Dosage Instructions** as the main heading.
- One continuous line: **Warning:** (bold) Take *one* (italic) tablet with H₂O (with `2` lowered) after meals.
- Next paragraph: Follow-up visit on May 4ᵗʰ (with `th` raised).

<!-- page -->

## Nesting & Misuse Traps

**Watch out:**
- **Overlapping (misnested) inline tags:**
```html
<!-- BROKEN: closing <strong> before <em> -->
<p><strong><em>Urgent notice</strong></em></p>
<!-- RIGHT: inner tag closes first -->
<p><strong><em>Urgent notice</em></strong></p>
```
Always close tags in **last-opened, first-closed** order.
- **Using `<strong>` instead of `<h2>` for section headings:** A bold paragraph is not a heading in the document outline; use `<h2>` for headings and `<strong>` for urgent inline phrases.

## Key Points
- Prefer `<strong>` (importance) and `<em>` (stress) over `<b>` and `<i>` when meaning matters.
- Use `<sup>` for superscripts (`4th`, exponents) and `<sub>` for subscripts (`H2O`).
- Close nested inline tags in strict reverse order (`<strong><em>...</em></strong>`).

# How CSS Works: Rules, Selectors, and Linking

**CSS (Cascading Style Sheets)** controls how HTML looks — colours, fonts, spacing, and layout — while keeping your HTML clean and semantic. Link an external stylesheet inside `<head>` with **`<link rel="stylesheet" href="styles.css">`**.

Every CSS rule has a **selector** and a declaration block of **`property: value;`** pairs:
- **Element selector (`h1`):** matches all `<h1>` elements.
- **Class selector (`.notice`):** matches any element with `class="notice"` (reusable across many elements!).
- **ID selector (`#banner`):** matches the single unique element with `id="banner"`.
- **Descendant selector (`nav a`):** matches any `<a>` nested inside `<nav>`.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Greenwood Clinic</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header id="top-bar">
    <h1>Greenwood Clinic</h1>
  </header>
  <p class="notice">Walk-in flu shots available today.</p>
</body>
</html>
```

```css
/* styles.css */
h1 {
  color: #1e3a5f;
}

.notice {
  background-color: #fef3c7;
  color: #78350f;
}
```

**What the browser renders (in reading order):**
- **Greenwood Clinic** appears in deep navy (`#1e3a5f`).
- Directly below, the notice paragraph sits inside a soft warm-yellow strip (`#fef3c7`) with dark amber text (`#78350f`).

<!-- page -->

## CSS Syntax Traps

**Watch out:**
- **Missing semicolon `;` between declarations:**
```css
/* BROKEN: missing ; after color breaks BOTH color and background-color! */
.notice {
  color: #78350f
  background-color: #fef3c7;
}
```
Always end every declaration with `;`, and remember `<link>` is a void element inside `<head>` (never `</link>`).

## Key Points
- Attach external CSS with `<link rel="stylesheet" href="styles.css">` inside `<head>`.
- A CSS rule pairs a selector (`h1`, `.class`, `#id`, `nav a`) with `property: value;` declarations.
- Prefer `.class` selectors for reusable styles and end every declaration with `;`.

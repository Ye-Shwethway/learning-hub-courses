# Fonts and Text Properties

Readable typography transforms a plain page immediately. Five core CSS properties cover 90% of text styling:
- **`font-family`:** a comma-separated **fallback stack** ending in a generic family (`sans-serif`, `serif`, or `monospace`), e.g. `"Segoe UI", Arial, sans-serif;`. Multi-word font names go in quotes.
- **`font-size`:** prefer **`rem`** (`1rem` = root font size, usually `16px`) so text scales cleanly with user preferences.
- **`font-weight`:** `400` (normal), `700` (bold).
- **`line-height`:** unitless multiplier like **`1.6`** (scales automatically with `font-size`).
- **`text-align`:** `left`, `center`, `right`.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Typography</title></head>
<body>
  <h1 class="page-title">Patient Discharge Notes</h1>
  <p>Rest well and drink plenty of fluids over the next 48 hours.</p>
</body>
</html>
```

```css
body {
  font-family: "Segoe UI", Arial, sans-serif;
  font-size: 1rem;
  line-height: 1.6;
}
.page-title {
  font-size: 2rem;
  font-weight: 700;
  text-align: center;
}
```

**What the browser renders (in reading order):**
- **Patient Discharge Notes** centered in bold `32px` (`2rem`) sans-serif text.
- Body paragraph in comfortable `16px` (`1rem`) text with generous `1.6×` vertical breathing room between lines.

<!-- page -->

## Typography Traps

**Watch out:**
- **Omitting a generic fallback or using fixed pixel `line-height`:**
```css
/* BROKEN: no generic fallback, and 16px line-height squashes 32px headings! */
body {
  font-family: "My Rare Font";
  line-height: 16px;
}
```
Always end `font-family` with `sans-serif` / `serif` / `monospace`, and use a unitless `line-height` like `1.5` or `1.6`.

## Key Points
- Always provide a `font-family` fallback stack ending in a generic family.
- Prefer `rem` for `font-size` and unitless ratios (`1.5`–`1.6`) for `line-height`.

# Borders, Margin, Padding, and Centering

- **`padding`** adds space *inside* the border (background colour fills padding).
- **`margin`** adds transparent space *outside* the border (separating sibling boxes).
- **Shorthand:** `padding: 12px 24px;` means **`12px` top/bottom, `24px` left/right**.
- **Centering a block container:** combine `max-width: 800px;` with **`margin: 0 auto;`** so the browser splits leftover horizontal space equally on left and right!
- **Borders:** `border: 1px solid #cbd5e1;` plus `border-radius: 8px;` for rounded corners.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Centered Card</title></head>
<body>
  <section class="panel">
    <h2>Office Hours</h2>
    <p>Monday to Friday, 8am to 5pm.</p>
  </section>
</body>
</html>
```

```css
.panel {
  max-width: 600px;
  margin: 24px auto;
  padding: 16px 24px;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
}
```

**What the browser renders (in reading order):**
- A `600px`-max-width rounded card centered horizontally in the viewport (`auto` left/right margins), with `24px` vertical breathing room outside and `16px`/`24px` padding inside.

<!-- page -->

## Vertical Margin Collapsing Trap

**Watch out:**
- **Vertical margins collapse instead of adding:**
```text
+-------------------+
|  p1 (margin-bottom: 24px)
+-------------------+
        24px   <-- NOT 40px! Larger margin wins!
+-------------------+
|  p2 (margin-top: 16px)
+-------------------+
```
```css
/* SURPRISE: gap between two stacked <p> is 24px, not 24 + 16 = 40px */
.first  { margin-bottom: 24px; }
.second { margin-top: 16px; }
```
Horizontal margins never collapse, and Flexbox/Grid `gap` (Module 09) never collapses either.

## Key Points
- Padding is inside the border (shows background); margin is outside the border (transparent).
- Center a fixed- or max-width block horizontally with `margin: 0 auto;`.
- Adjacent vertical margins in normal flow collapse to the **larger** of the two margins.

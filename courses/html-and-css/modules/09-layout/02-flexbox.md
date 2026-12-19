# Flexbox Layout (Modern Extension)

*(Modern extension beyond Duckett: Duckett's 2011 edition used CSS `float` hacks for multi-column layouts. Modern web pages use **Flexbox** for 1-dimensional rows or columns — navbars, button groups, and card rows.)*

Putting **`display: flex;`** on a parent container turns its direct children into **flex items** arranged along a **main axis** (default: horizontal `row`):
- **`justify-content`** aligns items along the **main axis** (`flex-start`, `center`, `space-between`).
- **`align-items`** aligns items along the **cross axis** (`center`, `stretch`).
- **`gap`** adds clean, non-collapsing spacing *between* items (`gap: 16px;`).
- **`flex-wrap: wrap;`** lets items wrap onto a second line on narrow screens.

<!-- page -->

## Complete Worked Example & ASCII Sketch

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Flex Navbar</title></head>
<body>
  <header class="navbar">
    <span class="brand">Greenwood Clinic</span>
    <nav class="nav-links">
      <a href="index.html">Home</a>
      <a href="services.html">Services</a>
      <a href="contact.html">Contact</a>
    </nav>
  </header>
</body>
</html>
```

```css
.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 24px;
}
.nav-links {
  display: flex;
  gap: 16px;
}
```

```text
+--------------------------------------------------+
| Greenwood Clinic          Home  Services Contact |
+--------------------------------------------------+
  ^-- space-between pushes logo left, links right --^
```

**What the browser renders (in reading order):**
- A single clean horizontal header bar: **Greenwood Clinic** on the far left, and **Home**, **Services**, **Contact** evenly spaced (`16px` apart) and vertically centered on the far right.

<!-- page -->

## Flex Axis Trap

**Watch out:**
- **Mixing up `justify-content` and `align-items` when `flex-direction: column`:**
```css
/* SURPRISE: in column direction, main axis is VERTICAL! */
.stack {
  display: flex;
  flex-direction: column;
  justify-content: center; /* centers VERTICALLY, not horizontally! */
  align-items: center;     /* centers HORIZONTALLY! */
}
```
Remember: `justify-content` ALWAYS follows `flex-direction` (the main axis); `align-items` is ALWAYS perpendicular to it.

## Key Points
- `display: flex;` lays out direct children in a 1D row (or column).
- Use `justify-content` on the main axis, `align-items` on the cross axis, and `gap` for clean spacing.
- Add `flex-wrap: wrap;` so rows adapt cleanly on smaller viewports.

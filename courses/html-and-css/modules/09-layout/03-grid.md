# CSS Grid Layout (Modern Extension)

*(Modern extension beyond Duckett: while Flexbox excels at 1D rows or columns, **CSS Grid** controls **2-dimensional rows AND columns simultaneously** — ideal for page shells and multi-column card grids.)*

Set **`display: grid;`** on the container and define column tracks with **`grid-template-columns`**:
- **Equal flexible columns:** `grid-template-columns: repeat(3, 1fr);` (`1fr` = one equal share of remaining space).
- **Sidebar + main content:** `grid-template-columns: 240px 1fr;`.
- **Spacing:** `gap: 24px;` adds uniform gutters between both rows and columns.

<!-- page -->

## Complete Worked Example & ASCII Sketch

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Clinic Grid</title></head>
<body>
  <div class="page-grid">
    <aside>Hours &amp; Map</aside>
    <main>Primary Care Services</main>
  </div>
</body>
</html>
```

```css
.page-grid {
  display: grid;
  grid-template-columns: 240px 1fr;
  gap: 24px;
}
```

```text
+--------------+------------------------------------+
|   240px      |              1fr                   |
| Hours & Map  |      Primary Care Services         |
+--------------+------------------------------------+
              ^-- 24px gap
```

**What the browser renders (in reading order):**
- Two side-by-side columns separated by a `24px` gutter: the left sidebar stays `240px` wide while `<main>` smoothly expands to fill all remaining viewport width (`1fr`).

<!-- page -->

## Fixed-Pixel Grid Overflow Trap

**Watch out:**
- **Hardcoding fixed pixel widths on every column:**
```css
/* BROKEN on laptops/tablets narrower than 1248px: triggers horizontal scrollbar! */
.cards {
  display: grid;
  grid-template-columns: 400px 400px 400px;
  gap: 24px;
}
/* RIGHT: fractional units scale smoothly */
.cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}
```

## Key Points
- Use CSS Grid (`display: grid`) for 2D page layouts and multi-column card grids.
- Prefer flexible `fr` tracks (`repeat(3, 1fr)` or `240px 1fr`) over rigid pixel widths.
- Use `gap` for clean gutters between rows and columns.

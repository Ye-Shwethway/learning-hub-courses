# Normal Flow and CSS Positioning

In **normal flow**, block elements (`<p>`, `<div>`, `<h1>`) stack vertically one under another, while inline elements (`<a>`, `<strong>`, `<span>`) flow left-to-right on a line.

CSS `position` lets you pull specific elements out of normal flow when needed (like a badge in a card corner or a sticky header):
- **`static`** (default) — normal flow; `top/right/bottom/left` have no effect.
- **`relative`** — stays in normal flow, nudged relative to its own spot AND creates a **positioning anchor** for `absolute` children!
- **`absolute`** — removed from flow and positioned relative to its **nearest positioned ancestor** (`position != static`), or the whole page if none exists.
- **`fixed`** — pinned to the browser viewport even while scrolling.

<!-- page -->

## Complete Worked Example & ASCII Sketch

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Corner Badge</title></head>
<body>
  <article class="card">
    <span class="badge">NEW</span>
    <h2>Flu Shots</h2>
  </article>
</body>
</html>
```

```css
.card {
  position: relative;
  padding: 20px;
  border: 1px solid #cbd5e1;
}
.badge {
  position: absolute;
  top: 8px;
  right: 8px;
}
```

```text
+-------------------------------+
|                       [ NEW ] |  <-- .badge pinned 8px from .card's top-right
|  Flu Shots                    |
+-------------------------------+
```

**What the browser renders (in reading order):**
- The bordered `.card` sits in normal flow, with **NEW** pinned cleanly inside its top-right corner (`8px` from top and right) because `.card` has `position: relative;`.

<!-- page -->

## The Missing-Anchor `absolute` Trap

**Watch out:**
- **Using `position: absolute` without `position: relative` on the parent card:**
```css
/* BROKEN: .card is static, so .badge flies all the way to the top-right of the entire browser page! */
.card { padding: 20px; }
.badge { position: absolute; top: 8px; right: 8px; }
```
Whenever you position a child with `position: absolute`, almost always add `position: relative` to its containing parent!

## Key Points
- Block elements stack vertically; inline elements flow horizontally.
- `position: absolute` positions relative to the nearest ancestor with `position: relative` (or non-static).
- Use `position: fixed` to pin an element to the viewport during scrolling.

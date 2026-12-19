# Colour Formats and Readable Contrast

CSS supports three main colour notations (plus transparency via alpha):
- **Hex (`#1e3a5f`):** 6 hex digits (`RRGGBB`, or shorthand `#fff` for `#ffffff`).
- **RGB (`rgb(30, 58, 95)` / `rgba(30, 58, 95, 0.8)`):** Red, Green, Blue channels `0–255` plus optional opacity `0.0–1.0`.
- **HSL (`hsl(214, 52%, 25%)`):** Hue (`0–360°`), Saturation (`0–100%`), Lightness (`0–100%`) — easiest for humans to lighten or darken a brand colour consistently!

For accessibility (WCAG AA), normal body text needs a **contrast ratio of at least 4.5:1** against its background.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Clinic Palette</title></head>
<body>
  <header class="hero">
    <h1>Greenwood Clinic</h1>
    <p>Trusted community care.</p>
  </header>
</body>
</html>
```

```css
body {
  background-color: #f8fafc;
  color: #0f172a;
}
.hero {
  background-color: hsl(214, 52%, 25%);
  color: #ffffff;
}
```

**What the browser renders (in reading order):**
- A crisp off-white page canvas (`#f8fafc`) with near-black body text (`#0f172a`, contrast > 15:1).
- The `.hero` banner fills with deep clinic blue (`hsl(214, 52%, 25%)`) and crisp white text (`#ffffff`, contrast > 10:1).

<!-- page -->

## Low-Contrast Trap

**Watch out:**
- **Light grey text on a white background:**
```css
/* BROKEN ACCESSIBILITY: #cccccc on #ffffff has ~1.6:1 contrast — unreadable! */
p {
  background-color: #ffffff;
  color: #cccccc;
}
```
Always pair light backgrounds with dark ink (`#1e293b` or darker) and dark backgrounds with light ink (`#f8fafc` or `#ffffff`).

## Key Points
- Write colours in hex (`#1e3a5f`), `rgb()`, or human-friendly `hsl()`.
- `color` sets foreground text colour; `background-color` sets the element's background fill.
- Aim for at least **4.5:1** contrast on body text for comfortable reading.

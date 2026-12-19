# Figures and Captions

When an image, diagram, or chart needs a visible caption, do not just drop a loose `<p>` underneath it. HTML5 provides **`<figure>`** to wrap the self-contained media unit and **`<figcaption>`** to attach the caption directly to it.

Notice the difference between `alt` and `<figcaption>`:
- **`alt`** replaces the image when it cannot be seen.
- **`<figcaption>`** is visible to *everyone* and adds context, attribution, or a figure number ("Figure 1: Handwashing steps").

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Hand Hygiene</title>
</head>
<body>
  <h1>Hand Hygiene Guide</h1>
  <figure>
    <img src="images/handwash.png" alt="Six illustrated steps for washing hands with soap" width="500" height="300">
    <figcaption>Figure 1: Scrub for at least 20 seconds covering palms, backs, and thumbs.</figcaption>
  </figure>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Hand Hygiene Guide** (`<h1>`).
- An indented figure block showing the `500 × 300` diagram, with the visible caption *Figure 1: Scrub for at least 20 seconds...* directly beneath it.

<!-- page -->

## Caption Placement Traps

**Watch out:**
- **Placing `<figcaption>` outside `<figure>`:**
```html
<!-- BROKEN: <figcaption> is orphaned outside <figure> -->
<figure>
  <img src="images/handwash.png" alt="Handwashing steps">
</figure>
<figcaption>Figure 1: Scrub for 20 seconds.</figcaption>
```
`<figcaption>` MUST live inside `<figure>`, as either its first or last child.

## Key Points
- Wrap captioned images or diagrams in `<figure>` with an inner `<figcaption>`.
- Keep both a meaningful `alt` on `<img>` and complementary visible text in `<figcaption>`.

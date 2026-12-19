# Images and Accessible Alt Text

The **`<img>`** element embeds an image into a page. Because an image contains no inner text, `<img>` is a **void element** (no closing `</img>` tag) with two essential attributes:
- **`src`** — the relative or absolute path to the image file (`images/clinic-front.jpg`).
- **`alt`** — concise alternative text describing the image for screen readers and shown if the image fails to load. For purely decorative icons or dividers, use an empty `alt=""` so screen readers skip them cleanly.

Adding **`width`** and **`height`** (in pixels, without `px`) lets the browser reserve space before the image finishes downloading, preventing the page from jumping around.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Greenwood Clinic Entrance</title>
</head>
<body>
  <h1>Visit Greenwood Clinic</h1>
  <img src="images/entrance.jpg" alt="Wheelchair ramp leading to the glass doors of Greenwood Clinic" width="600" height="400">
  <p>Step-free access is available at the north entrance.</p>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Visit Greenwood Clinic** (`<h1>`).
- A `600 × 400` photograph of the clinic entrance (or, if offline/broken, the fallback text *Wheelchair ramp leading to the glass doors of Greenwood Clinic*).
- Below the image, the paragraph explaining step-free access.

<!-- page -->

## Missing `alt` & Broken Path Traps

**Watch out:**
- **Omitting `alt` entirely or writing unhelpful `alt="image"`:**
```html
<!-- BROKEN: missing alt attribute forces screen readers to read "IMG_4821.jpg" -->
<img src="images/IMG_4821.jpg">
<!-- RIGHT: concise description of what the image conveys -->
<img src="images/IMG_4821.jpg" alt="Nurse checking a patient's blood pressure">
```
- **Closing `<img>` with `</img>`:** `<img>` is a void tag — never write `</img>`.

## Key Points
- Every `<img>` requires `src` and `alt` (`alt=""` only for purely decorative images).
- Set `width` and `height` attributes so the browser reserves layout space while loading.
- `<img>` is a void element and takes no closing tag.

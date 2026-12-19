# The CSS Box Model and `box-sizing`

CSS treats every HTML element as a rectangular box made of four concentric layers:

```text
+-----------------------------------+
|            MARGIN (outside)       |
|  +-----------------------------+  |
|  |       BORDER (edge)         |  |
|  |  +-----------------------+  |  |
|  |  |   PADDING (inside)    |  |  |
|  |  |  +-----------------+  |  |  |
|  |  |  |     CONTENT     |  |  |  |
|  |  |  +-----------------+  |  |  |
|  |  +-----------------------+  |  |
|  +-----------------------------+  |
+-----------------------------------+
```

By default (`box-sizing: content-box`), setting `width: 300px; padding: 20px; border: 2px solid;` produces a total rendered width of **`300 + 20 + 20 + 2 + 2 = 344px`**! Setting **`box-sizing: border-box;`** makes `width: 300px` include padding and border so the rendered box stays **exactly `300px` wide**.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Box Model</title></head>
<body>
  <article class="card">
    <h2>Flu Clinic</h2>
    <p>Open 8am to 5pm.</p>
  </article>
</body>
</html>
```

```css
* {
  box-sizing: border-box;
}
.card {
  width: 300px;
  padding: 20px;
  border: 2px solid #cbd5e1;
}
```

**What the browser renders (in reading order):**
- A clean `300px`-wide bordered card (`2px` light-grey edge) with `20px` of inner breathing room around **Flu Clinic** and *Open 8am to 5pm.* — total width stays `300px`, never overflowing to `344px`.

<!-- page -->

## The `content-box` Overflow Trap

**Watch out:**
- **Forgetting `box-sizing: border-box` on `width: 100%` elements:**
```css
/* BROKEN under default content-box: 100% + 40px padding overflows the screen horizontally! */
.panel {
  width: 100%;
  padding: 20px;
}
```
Start every stylesheet with `* { box-sizing: border-box; }` so `width` means *total* box width.

## Key Points
- Every box has four layers from inside out: **content → padding → border → margin**.
- Under default `content-box`, padding and border *add* to `width`; under `border-box`, they fit *inside* `width`.
- Put `* { box-sizing: border-box; }` at the top of your CSS to prevent overflow surprises.

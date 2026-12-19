# Native Audio and Video Elements

Modern browsers play media natively using HTML5 **`<video>`** and **`<audio>`** — no plugins required. Inside each element, list one or more **`<source src="..." type="...">`** tags so the browser picks the first format it supports, followed by plain fallback text for very old browsers.

Key boolean attributes (attributes whose mere presence turns a feature on):
- **`controls`** — displays the browser's play/pause, timeline, and volume bar.
- **`muted`** — starts muted (required by browsers if you ever use `autoplay`).
- **`poster="thumb.jpg"`** (on `<video>`) — shows a preview image before playback begins.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Inhaler Demo</title>
</head>
<body>
  <h1>How to Use Your Inhaler</h1>
  <video controls width="640" poster="images/inhaler-poster.jpg">
    <source src="media/inhaler.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <h2>Audio Summary</h2>
  <audio controls>
    <source src="media/inhaler-guide.mp3" type="audio/mpeg">
    Your browser does not support HTML5 audio.
  </audio>
</body>
</html>
```

**What the browser renders (in reading order):**
- **How to Use Your Inhaler** (`<h1>`).
- A `640px`-wide video player displaying the poster image with play, scrub bar, volume, and fullscreen buttons at the bottom.
- **Audio Summary** (`<h2>`), followed by a compact horizontal audio player bar with play/pause and volume controls.

<!-- page -->

## Media Usability Traps

**Watch out:**
- **Omitting `controls` on `<video>` or `<audio>`:**
```html
<!-- BROKEN: visitor sees a frozen rectangle (or nothing at all for <audio>) with no Play button! -->
<video width="640">
  <source src="media/inhaler.mp4" type="video/mp4">
</video>
```
Always include `controls` unless you are building custom JavaScript playback controls, and avoid unmuted `autoplay` — browsers block it and visitors hate surprise noise.

## Key Points
- Use `<video controls>` and `<audio controls>` with nested `<source src="..." type="...">` elements.
- Include brief fallback text inside `<video>` / `<audio>` for unsupported browsers.
- `controls` is a boolean attribute — without it, users have no play button.

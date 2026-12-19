# In-Page Fragments and Opening New Tabs

Long pages benefit from **in-page jump links** (fragments) so visitors can leap directly to a section:
1. Give the target element a unique **`id`** attribute: `<h2 id="faq">Frequently Asked Questions</h2>`.
2. Link to it with a leading `#`: `<a href="#faq">Jump to FAQ</a>`.

To open an external link in a **new browser tab**, add **`target="_blank"`** paired with **`rel="noopener noreferrer"`** (a security best practice that stops the newly opened tab from accessing your page's window object).

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Patient FAQ</title>
</head>
<body>
  <h1 id="top">Patient Guide</h1>
  <p><a href="#faq">Jump to FAQ</a> | <a href="https://www.who.int" target="_blank" rel="noopener noreferrer">WHO Guidelines (new tab)</a></p>
  <h2 id="faq">Frequently Asked Questions</h2>
  <p>Bring your photo ID to your first appointment.</p>
  <p><a href="#top">Back to top</a></p>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Patient Guide** (`<h1>`, anchored with `id="top"`).
- Two inline links: clicking **Jump to FAQ** scrolls straight to the `<h2>` below; clicking **WHO Guidelines (new tab)** opens WHO in a fresh tab safely.
- **Frequently Asked Questions** (`<h2>`), its answer paragraph, and a **Back to top** link that scrolls back to `id="top"`.

<!-- page -->

## Fragment & Security Traps

**Watch out:**
- **Putting `#` inside the `id` attribute:**
```html
<!-- BROKEN: id should NOT contain # -->
<h2 id="#faq">FAQ</h2>
<a href="#faq">Jump to FAQ</a>
<!-- RIGHT: # goes ONLY in href -->
<h2 id="faq">FAQ</h2>
<a href="#faq">Jump to FAQ</a>
```
- **Duplicate `id` values:** Every `id` on a page must be unique; duplicating `id="faq"` causes the browser to jump only to the first match.

## Key Points
- Pair `id="section-name"` on the target with `href="#section-name"` on the link (`#` goes only in `href`).
- Every `id` in an HTML document must be unique.
- Pair `target="_blank"` with `rel="noopener noreferrer"` whenever opening a link in a new tab.

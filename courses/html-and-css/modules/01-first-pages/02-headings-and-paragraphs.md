# Headings and Paragraphs

HTML provides six heading levels — **`<h1>`** (main page heading) down to **`<h6>`** (deepest subheading) — plus **`<p>`** for paragraphs, **`<br>`** for a line break inside a paragraph (like a postal address), and **`<hr>`** for a thematic break between topics.

Two core rules from Duckett:
1. **Choose heading levels by document outline, not by font size.** Use one `<h1>` for the page's main title, `<h2>` for major sections, and `<h3>` for subsections under an `<h2>`. Never skip from `<h1>` straight to `<h4>` just because you want smaller text (we style font sizes in CSS later!).
2. **HTML collapses whitespace.** Extra spaces, tabs, and blank lines in your source file collapse into a single space in the browser — use `<p>` to start a new paragraph.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Patient Guide</title>
</head>
<body>
  <h1>Patient Guide</h1>
  <p>Please arrive ten minutes before your appointment.</p>
  <hr>
  <h2>Visiting Hours</h2>
  <p>Monday to Friday: 8:00 AM to 5:00 PM.<br>Saturday: 9:00 AM to 1:00 PM.</p>
  <h3>Emergency Care</h3>
  <p>For urgent symptoms outside clinic hours, call emergency services.</p>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Patient Guide** in large bold text (`<h1>`), followed by a paragraph with vertical spacing below it.
- A thin horizontal rule (`<hr>`) spanning the page width.
- **Visiting Hours** in medium-large bold text (`<h2>`), followed by two address-style lines stacked tightly together by `<br>` inside one paragraph.
- **Emergency Care** in slightly smaller bold text (`<h3>`), followed by its paragraph.

<!-- page -->

## Common Heading & Break Traps

**Watch out:**
- **Using `<br><br>` to fake paragraphs or skipping heading levels:**
```html
<!-- BROKEN: skipping h2/h3 and faking paragraphs with <br><br> -->
<h1>Clinic News</h1>
<h4>Spring Flu Shots</h4>
First paragraph.<br><br>Second paragraph.
```
Use `<h2>` under `<h1>`, and wrap each real paragraph in its own `<p>...</p>` element so screen readers and CSS spacing work cleanly.

## Key Points
- Use `<h1>` through `<h6>` to express logical hierarchy, without skipping levels.
- Browsers collapse consecutive spaces and newlines; use `<p>` for separate paragraphs.
- `<br>` inserts a single line break inside a paragraph; `<hr>` marks a thematic break.

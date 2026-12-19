# Anatomy of a Web Page

Every web page is a plain text file written in **HTML (HyperText Markup Language)**. HTML uses **tags** wrapped in angle brackets (`<tag>...</tag>`) to tell the browser *what each piece of content is* — a title, a heading, or a paragraph.

Every modern HTML5 document follows one skeleton:
1. **`<!DOCTYPE html>`** on line 1 — tells the browser to use modern HTML5 standards mode.
2. **`<html lang="en">...</html>`** — the root element wrapping the entire page.
3. **`<head>...</head>`** — metadata *about* the page (such as `<meta charset="UTF-8">` and `<title>`). Nothing inside `<head>` is drawn in the main page window; `<title>` sets the **browser tab label**.
4. **`<body>...</body>`** — everything the visitor actually sees inside the browser window.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Greenwood Clinic</title>
</head>
<body>
  <h1>Welcome to Greenwood Clinic</h1>
  <p>Open Monday to Friday, 8:00 AM to 5:00 PM.</p>
</body>
</html>
```

**What the browser renders (in reading order):**
- The browser tab displays **Greenwood Clinic** (from `<title>`).
- Inside the white page area, a large bold heading reads **Welcome to Greenwood Clinic**.
- Directly below it on a new line, normal body text reads *Open Monday to Friday, 8:00 AM to 5:00 PM.*
- Neither `<meta charset="UTF-8">` nor `<title>` appears inside the page body.

<!-- page -->

## Common Beginner Traps

**Watch out:**
- **Putting visible content inside `<head>` or forgetting to close tags:**
```html
<!-- BROKEN: heading placed in <head> and unclosed <p> -->
<head>
  <title>My Clinic</title>
  <h1>Welcome</h1>
</head>
<body>
  <p>Hours: 8am to 5pm
</body>
```
Keep `<title>` and `<meta>` inside `<head>`, put all visible elements inside `<body>`, and always pair opening tags (`<p>`) with closing tags (`</p>`).
- **Omitting `<!DOCTYPE html>`:** Without the doctype declaration, browsers fall back to legacy "quirks mode", causing subtle layout bugs later when you add CSS.

## Key Points
- Start every HTML5 file with `<!DOCTYPE html>` and `<html lang="en">`.
- `<head>` holds page metadata (`<meta charset="UTF-8">`, `<title>`); `<body>` holds all visible content.
- An opening tag `<p>` plus content plus closing tag `</p>` forms one **HTML element**.

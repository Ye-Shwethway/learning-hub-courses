# Absolute and Relative Links

Links turn isolated pages into the World Wide Web. The **anchor element `<a>`** uses the **`href`** attribute to set the destination, and the text between `<a>` and `</a>` is what the visitor clicks:

- **Absolute URL:** includes the full scheme and domain (`https://www.who.int`) — used for linking to **external websites**.
- **Relative URL:** gives a path relative to the current file — used for pages **inside your own site**:
  - Same folder: `href="services.html"`
  - Child folder: `href="guides/flu.html"`
  - Parent folder (up one level): `href="../index.html"`
- **Email link:** `href="mailto:care@greenwood.example"` opens the user's email client.

<!-- page -->

## Complete Worked Example

Suppose this file lives at `pages/about.html` inside your site folder:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>About Greenwood Clinic</title>
</head>
<body>
  <h1>About Us</h1>
  <p>Return to the <a href="../index.html">home page</a> or read our <a href="hours.html">clinic hours</a>.</p>
  <p>Visit the <a href="https://www.who.int">World Health Organization</a> for global health updates.</p>
  <p>Questions? <a href="mailto:care@greenwood.example">Email our desk</a>.</p>
</body>
</html>
```

**What the browser renders (in reading order):**
- **About Us** (`<h1>`).
- Three paragraphs where **home page**, **clinic hours**, **World Health Organization**, and **Email our desk** appear underlined in blue (turning purple once visited).
- Clicking **home page** navigates up one folder from `pages/` to `index.html`.

<!-- page -->

## Broken Path Traps

**Watch out:**
- **Forgetting `https://` on external links or miscounting `../`:**
```html
<!-- BROKEN: missing https:// makes the browser look for a local file named www.who.int! -->
<a href="www.who.int">WHO</a>
<!-- BROKEN: missing ../ when pages/about.html wants root index.html -->
<a href="index.html">Home</a>
```
Always include `https://` on external links, and trace your folder tree carefully when using `../`.
- **Vague link text like `<a href="hours.html">Click here</a>`:** Screen-reader users often scan a list of links out of context — write descriptive link text like `clinic hours`.

## Key Points
- Use `<a href="...">descriptive text</a>` to create links.
- External sites need full absolute URLs starting with `https://`; internal pages use relative paths (`hours.html`, `../index.html`).
- `mailto:` links open an email draft to the given address.

# Semantic Page Landmarks

Early web pages wrapped every region in generic `<div>` boxes (`<div id="header">`, `<div id="footer">`). HTML5 introduced **semantic landmark elements** that describe each region's *role* to browsers, search engines, and screen readers:

- **`<header>`** — introductory banner (site title, logo, or article heading).
- **`<nav>`** — primary navigation links.
- **`<main>`** — the single dominant content area unique to this page (only **one** visible `<main>` per page!).
- **`<article>`** — a self-contained piece of content (a news post, clinic notice, or product card).
- **`<section>`** — a thematic grouping inside a page, usually with its own heading.
- **`<footer>`** — closing info (copyright, contact details, secondary links).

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
  <header>
    <h1>Greenwood Clinic</h1>
    <nav>
      <p>Home | Services | Contact</p>
    </nav>
  </header>
  <main>
    <article>
      <h2>Flu Vaccinations Available</h2>
      <p>Walk-in appointments are open every weekday morning.</p>
    </article>
  </main>
  <footer>
    <p>Copyright 2026 Greenwood Clinic.</p>
  </footer>
</body>
</html>
```

**What the browser renders (in reading order):**
- Top region (`<header>`): **Greenwood Clinic** (`<h1>`) followed by the navigation text.
- Main content region (`<main>` → `<article>`): **Flu Vaccinations Available** (`<h2>`) followed by its notice paragraph.
- Bottom region (`<footer>`): *Copyright 2026 Greenwood Clinic.*
- Visually, semantic tags look like plain stacked blocks until CSS styles them — their immediate superpower is crystal-clear structure and accessibility.

<!-- page -->

## Landmark Traps

**Watch out:**
- **Multiple `<main>` elements or nesting `<main>` inside `<header>`:**
```html
<!-- BROKEN: two <main> elements on one page -->
<body>
  <main><p>First part</p></main>
  <main><p>Second part</p></main>
</body>
```
A page should have **exactly one** `<main>`, placed directly inside `<body>`, with `<article>` or `<section>` elements inside it.

## Key Points
- Prefer `<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, and `<footer>` over generic `<div>` soup.
- Include only **one** `<main>` landmark per page for the unique primary content.
- Semantic elements improve accessibility, SEO, and readability before you write a single line of CSS.

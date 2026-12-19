# Capstone Part 1: Plan a Small Site

Before writing CSS, real web projects start with a **site map** and a **semantic wireframe** so every page shares one consistent navigation shell:

```text
+---------------------------------------------------+
| <header>  Greenwood Clinic   [Home] [Services] [Contact]
+---------------------------------------------------+
| <main>                                            |
|   Hero section (h1 + intro + figure)              |
|   Services grid (3 cards)                         |
+---------------------------------------------------+
| <footer>  Copyright & Clinic Address              |
+---------------------------------------------------+
```

Our 3-page clinic micro-site links `index.html`, `services.html`, and `contact.html`, all sharing one external stylesheet `styles.css`.

<!-- page -->

## Complete Worked Example: Shared Page Shell

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Greenwood Clinic — Home</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="site-header">
    <h1>Greenwood Clinic</h1>
    <nav>
      <ul>
        <li><a href="index.html" aria-current="page">Home</a></li>
        <li><a href="services.html">Services</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </nav>
  </header>
  <main>
    <section>
      <h2>Compassionate Primary Care</h2>
      <p>Serving our neighborhood six days a week.</p>
    </section>
  </main>
  <footer>
    <p>42 Elm Street — Greenwood Clinic</p>
  </footer>
</body>
</html>
```

**What the browser renders (in reading order):**
- Browser tab shows **Greenwood Clinic — Home** and loads `styles.css`.
- Header with title and 3-link navigation list (Home marked active), `<main>` section with `<h2>` and `<p>`, and `<footer>` at the bottom.

<!-- page -->

## Planning Traps

**Watch out:**
- **Inconsistent navigation links across pages:**
```html
<!-- BROKEN: Home uses "services.html", Contact accidentally links to "service.html" (404!) -->
<a href="service.html">Services</a>
```
Lock your exact filenames (`index.html`, `services.html`, `contact.html`, `styles.css`) up front so every page matches.

## Key Points
- Sketch the site map and semantic landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`) before coding.
- Share one external `styles.css` across all pages for consistent design.

# Building a Semantic Navigation Bar

Almost every multi-page website uses the exact same semantic pattern for its navigation bar:
1. Wrap the bar in **`<nav>`** (usually inside `<header>`).
2. Inside `<nav>`, place an unordered list **`<ul>`** where each **`<li>`** contains one **`<a>`** link.
3. Mark the link for the **current page** with `aria-current="page"` so screen readers announce which page is active.

Later, CSS Flexbox (Module 09) turns this vertical bullet list into a horizontal top bar without changing a single HTML tag!

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Greenwood Clinic — Home</title>
</head>
<body>
  <header>
    <h1>Greenwood Clinic</h1>
    <nav aria-label="Main navigation">
      <ul>
        <li><a href="index.html" aria-current="page">Home</a></li>
        <li><a href="services.html">Services</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </nav>
  </header>
  <main>
    <p>Welcome to our neighborhood clinic.</p>
  </main>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Greenwood Clinic** (`<h1>`).
- A bulleted list of three clickable links (**Home**, **Services**, **Contact**).
- Below the header, the main welcome paragraph.

<!-- page -->

## Navigation Markup Traps

**Watch out:**
- **Dumping bare `<a>` tags without a list or putting `<a>` outside `<li>`:**
```html
<!-- BROKEN: <a> is a direct child of <ul> instead of <li> -->
<nav>
  <ul>
    <a href="index.html"><li>Home</li></a>
  </ul>
</nav>
<!-- RIGHT: <li> wraps <a> -->
<nav>
  <ul>
    <li><a href="index.html">Home</a></li>
  </ul>
</nav>
```

## Key Points
- The standard navigation bar structure is `<nav> → <ul> → <li> → <a href="...">`.
- Place `<a>` *inside* `<li>`, never `<li>` inside `<a>`.
- Use `aria-current="page"` on the link pointing to the active page.

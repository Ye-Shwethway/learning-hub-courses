# Capstone Part 3: Style and Review

In the final step, bring your clinic micro-site to life with one clean, cohesive stylesheet:
1. **Box-sizing & base typography** on `*` and `body`.
2. **Flexbox header** (`.site-header`) pushing the brand left and nav links right.
3. **Centered container** (`.container`) with `max-width` and `margin: 0 auto`.
4. **CSS Grid service cards** (`.cards`) using `repeat(3, 1fr)` and `gap`.

<!-- page -->

## Complete Worked Stylesheet & ASCII Layout

```css
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "Segoe UI", Arial, sans-serif;
  color: #0f172a;
  background-color: #f8fafc;
  line-height: 1.6;
}
.site-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  background-color: #1e3a5f;
  color: #ffffff;
}
.container {
  max-width: 960px;
  margin: 0 auto;
  padding: 24px;
}
.cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}
```

```text
+-------------------------------------------------------+
| Greenwood Clinic               Home  Services Contact |
+-------------------------------------------------------+
|     +-------------+ +-------------+ +-------------+   |
|     | Primary     | | Lab         | | Vaccines    |   |
|     | Care        | | Testing     | |             |   |
|     +-------------+ +-------------+ +-------------+   |
+-------------------------------------------------------+
```

**What the browser renders (in reading order):**
- Full-width deep-navy header bar with white brand title left and links right.
- Centered `960px` container displaying three equal-width service cards side by side with `20px` gutters on a soft off-white canvas.

<!-- page -->

## Final Launch Review Checklist

**Watch out:**
- **Shipping without checking contrast, `alt` text, and `box-sizing`:**
```css
/* BROKEN FINAL POLISH: forgets border-box and uses unreadable contrast */
.site-header { background-color: #1e3a5f; color: #334155; }
```
Before calling any site finished, verify: valid `<!DOCTYPE html>`, descriptive `alt` on every image, linked `<label for>` on every input, 4.5:1 text contrast, and `* { box-sizing: border-box; }`.

## Key Points
- Combine `box-sizing: border-box`, readable typography, Flexbox headers, and CSS Grid card sections into one clean stylesheet.
- Always run a final semantic & accessibility review before publishing a site.

# Quotations, Citations, and Abbreviations

HTML includes dedicated elements for quoting sources and explaining technical terms:

- **`<blockquote>`** — a longer, standalone quoted passage (usually contains `<p>` inside it; optional `cite="https://..."` attribute). Browsers indent it from the left margin.
- **`<q>`** — a short inline quotation inside a sentence; browsers automatically add quotation marks.
- **`<cite>`** — the title of a work (a book, clinical guideline, or paper).
- **`<abbr title="Full Term">`** — an abbreviation or acronym; hovering displays the full expansion from `title`.
- **`<del>`** and **`<ins>`** — deleted text (struck through) and inserted replacement text (underlined).

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Clinical Reference</title>
</head>
<body>
  <h1>Hydration Guideline</h1>
  <p>According to <abbr title="World Health Organization">WHO</abbr> guidance in <cite>Oral Rehydration Therapy</cite>:</p>
  <blockquote cite="https://www.who.int">
    <p>Early oral rehydration prevents severe dehydration in most mild cases.</p>
  </blockquote>
  <p>Fee updated: <del>$25</del> <ins>$20</ins>.</p>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Hydration Guideline** (`<h1>`).
- Sentence showing `WHO` (dotted underline in many browsers; hovering shows *World Health Organization*) and *Oral Rehydration Therapy* in italics.
- An indented block quote reading *Early oral rehydration prevents severe dehydration in most mild cases.*
- Last line: Fee updated: ~~$25~~ <u>$20</u>.

<!-- page -->

## Quotation Traps

**Watch out:**
- **Adding manual quotes around `<q>`:**
```html
<!-- BROKEN: double quotation marks rendered! -->
<p>She said <q>"Rest for two days."</q></p>
<!-- RIGHT: let <q> add the quotes -->
<p>She said <q>Rest for two days.</q></p>
```
- **Omitting `title` on `<abbr>`:** `<abbr>BP</abbr>` without `title="Blood Pressure"` gives the reader no expansion on hover.

## Key Points
- Use `<blockquote>` for standalone block quotes and `<q>` for short inline quotes (without manual quote marks).
- Use `<abbr title="...">` to expand abbreviations on hover, and `<cite>` for titles of works.
- `<del>` and `<ins>` mark editorial removals and additions clearly.

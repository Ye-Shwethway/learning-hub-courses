# Basic Table Structure

HTML tables display genuine **tabular data** — grids like clinic hours, fee schedules, or lab results (never use tables for page layout; CSS handles layout in Module 09!).

Every table is built row by row from three core tags:
- **`<table>`** — wraps the entire grid.
- **`<tr>`** (*table row*) — defines one horizontal row.
- **`<td>`** (*table data*) — defines one data cell inside a `<tr>`.

Every row in a basic table should have the **exact same number of cells** so columns align cleanly.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Clinic Fees</title>
</head>
<body>
  <h1>Clinic Fees</h1>
  <table>
    <tr>
      <td>Consultation</td>
      <td>$25</td>
    </tr>
    <tr>
      <td>Blood Panel</td>
      <td>$40</td>
    </tr>
  </table>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Clinic Fees** (`<h1>`).
- A neat 2-row × 2-column grid (without visible borders until CSS styles them):
  - Row 1: `Consultation` | `$25`
  - Row 2: `Blood Panel` | `$40`
- Both columns auto-size to fit their widest cell.

<!-- page -->

## Table Structure Traps

**Watch out:**
- **Mismatched cell counts across rows:**
```html
<!-- BROKEN: row 1 has 2 cells, row 2 has 3 cells — ragged misalignment! -->
<table>
  <tr><td>Consultation</td><td>$25</td></tr>
  <tr><td>Blood Panel</td><td>$40</td><td>Same day</td></tr>
</table>
```
Keep every `<tr>` at the same column count (or use an empty `<td></td>` placeholder if a cell has no value).

## Key Points
- Build tables row by row: `<table> → <tr> → <td>`.
- Use tables strictly for tabular data, never for general page layout.
- Keep the same number of cells per row so columns stay aligned.

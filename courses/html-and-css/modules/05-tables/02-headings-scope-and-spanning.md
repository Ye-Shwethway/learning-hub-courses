# Table Headings, Scope, and Spanning

Use **`<th>`** (*table header*) instead of `<td>` for column and row headers. Browsers render `<th>` bold and centered, and adding **`scope="col"`** (for column headers) or **`scope="row"`** (for row headers) tells screen readers which data cells each header labels!

To merge cells across columns or rows:
- **`colspan="2"`** stretches one cell across 2 columns horizontally.
- **`rowspan="2"`** stretches one cell down across 2 rows vertically.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Weekly Shifts</title>
</head>
<body>
  <table>
    <tr>
      <th scope="col">Shift</th>
      <th scope="col">Monday</th>
      <th scope="col">Tuesday</th>
    </tr>
    <tr>
      <th scope="row">Morning</th>
      <td colspan="2">Dr. Lin (both days)</td>
    </tr>
    <tr>
      <th scope="row">Afternoon</th>
      <td>Dr. Ko</td>
      <td>Dr. Su</td>
    </tr>
  </table>
</body>
</html>
```

**What the browser renders (in reading order):**
- Header row in bold: **Shift** | **Monday** | **Tuesday**.
- Morning row: **Morning** (bold) | `Dr. Lin (both days)` spanning neatly across both Monday and Tuesday columns.
- Afternoon row: **Afternoon** (bold) | `Dr. Ko` | `Dr. Su`.

<!-- page -->

## Spanning Math Trap

**Watch out:**
- **Forgetting to omit the absorbed cell when using `colspan`:**
```html
<!-- BROKEN: row has 1 th + colspan="2" + 1 extra td = 4 columns in a 3-column table! -->
<tr>
  <th scope="row">Morning</th>
  <td colspan="2">Dr. Lin</td>
  <td>Extra cell sticks out!</td>
</tr>
```
Count total column slots per row: `1 + 2 = 3` — remove the extra `<td>`!

## Key Points
- Use `<th scope="col">` for column headings and `<th scope="row">` for row headings.
- `colspan="N"` merges `N` columns; `rowspan="N"` merges `N` rows.
- Always reduce the number of remaining cells in the row (or subsequent row for `rowspan`) so total column counts match.

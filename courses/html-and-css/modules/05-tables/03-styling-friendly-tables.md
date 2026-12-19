# Captions, `thead`, `tbody`, and `tfoot`

Long or styled tables should split rows into three semantic sections and carry a title:
- **`<caption>`** — must be the **first child of `<table>`**; gives the table a visible, screen-reader-announced title.
- **`<thead>`** — wraps the header row(s). When a long table is printed across pages, browsers repeat `<thead>` at the top of each page!
- **`<tbody>`** — wraps the main data rows (easy to zebra-stripe with CSS later).
- **`<tfoot>`** — wraps summary/total rows at the bottom.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Invoice Summary</title>
</head>
<body>
  <table>
    <caption>January Clinic Supplies</caption>
    <thead>
      <tr>
        <th scope="col">Item</th>
        <th scope="col">Cost</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>Bandages</td><td>$14</td></tr>
      <tr><td>Gloves</td><td>$19</td></tr>
    </tbody>
    <tfoot>
      <tr><th scope="row">Total</th><td>$33</td></tr>
    </tfoot>
  </table>
</body>
</html>
```

**What the browser renders (in reading order):**
- Centered above the grid: *January Clinic Supplies* (`<caption>`).
- Bold column header row (**Item** | **Cost**), followed by the two body rows (`Bandages | $14`, `Gloves | $19`), and finally the footer total row (**Total** | `$33`).

<!-- page -->

## Caption Order Trap

**Watch out:**
- **Placing `<caption>` at the bottom of `<table>` or inside `<thead>`:**
```html
<!-- BROKEN: <caption> is NOT the first child of <table> -->
<table>
  <thead><tr><th>Item</th></tr></thead>
  <caption>Supplies</caption>
</table>
```
`<caption>` must always come immediately after `<table>`.

## Key Points
- Put `<caption>` as the **first child** of `<table>` to title the data clearly.
- Group header, data, and summary rows in `<thead>`, `<tbody>`, and `<tfoot>`.

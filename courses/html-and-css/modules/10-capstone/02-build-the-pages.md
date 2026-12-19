# Capstone Part 2: Build Services & Contact Content

Now populate `<main>` with the two richest HTML structures from earlier modules:
1. **A semantic fee table (`services.html`):** `<caption>`, `<thead>` with `<th scope="col">`, and `<tbody>` rows.
2. **An accessible booking form (`contact.html`):** `<form action="/contact" method="post">`, `<fieldset>` + `<legend>`, linked `<label for>` + `<input id name required>`, `<textarea>`, and `<button type="submit">`.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Greenwood Clinic — Services</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main>
    <h1>Services &amp; Fees</h1>
    <table>
      <caption>Standard Clinic Fees</caption>
      <thead>
        <tr><th scope="col">Service</th><th scope="col">Fee</th></tr>
      </thead>
      <tbody>
        <tr><td>Consultation</td><td>$25</td></tr>
        <tr><td>Blood Panel</td><td>$40</td></tr>
      </tbody>
    </table>
  </main>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Services & Fees** (`<h1>`).
- Table titled *Standard Clinic Fees* with bold column headers (**Service** | **Fee**) above two clean data rows (`Consultation | $25`, `Blood Panel | $40`).

<!-- page -->

## Integration Traps

**Watch out:**
- **Forgetting `name` or `required` when assembling a larger form:**
```html
<!-- BROKEN: looks fine visually, yet submits empty or without the email field! -->
<label for="em">Email</label>
<input id="em" type="email">
```
Check every form control for all four essentials: `id` (matching `<label for>`), `name`, `type`, and `required` where mandatory.

## Key Points
- Combine semantic tables (`<caption>`, `<thead>`, `<tbody>`, `scope="col"`) and accessible forms (`<label for>`, `name`, `required`) inside `<main>`.
- Validate every form control's `for`/`id` pair and `name` attribute before styling.

# Labels, Fieldsets, and Built-In Validation

Accessible, professional forms connect every control to a **`<label for="field-id">`** whose `for` attribute matches the input's **`id`**. Clicking the label focuses the input (or toggles the checkbox!), and screen readers announce the label when the user enters the field.

Group related fields inside **`<fieldset>`** titled by **`<legend>`**, and let the browser catch obvious mistakes before submission using HTML5 validation attributes:
- **`required`** — blocks submit if the field is empty.
- **`min` / `max`** — numeric bounds on `<input type="number">`.
- **`minlength` / `maxlength`** — character count limits.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Patient Registration</title>
</head>
<body>
  <form action="/register" method="post">
    <fieldset>
      <legend>Patient Details</legend>
      <p>
        <label for="full-name">Full Name</label>
        <input id="full-name" name="full_name" type="text" required>
      </p>
      <p>
        <label for="age">Age</label>
        <input id="age" name="age" type="number" min="0" max="120" required>
      </p>
    </fieldset>
    <button type="submit">Register</button>
  </form>
</body>
</html>
```

**What the browser renders (in reading order):**
- A bordered box (`<fieldset>`) with **Patient Details** (`<legend>`) interrupting its top border.
- Two labeled fields (**Full Name** and **Age**); clicking either label places the cursor straight inside its box.
- Clicking **Register** with an empty name or `Age = 150` displays a built-in browser validation tooltip and halts submission.

<!-- page -->

## Label & Placeholder Traps

**Watch out:**
- **Mismatched `for` and `id`, or using `placeholder` instead of `<label>`:**
```html
<!-- BROKEN: for="email" does not match id="user-email", and placeholder vanishes when typing! -->
<label for="email">Email</label>
<input id="user-email" name="email" type="email" placeholder="Email">
```
Always match `for` and `id` character-for-character, and never drop `<label>` in favor of `placeholder`.

## Key Points
- Pair `<label for="x">` with `<input id="x" name="...">` on every form control.
- Use `<fieldset>` and `<legend>` to group related inputs semantically.
- Add `required`, `min`, and `max` for zero-JavaScript client-side validation.

# Text Inputs, Radios, Checkboxes, and Selects

HTML gives you specialized controls for every kind of user input:
- **Single-line inputs:** `<input type="text">`, `<input type="email">`, `<input type="password">`.
- **Multi-line text:** `<textarea name="notes" rows="4"></textarea>` (note: NOT a void tag!).
- **Radio buttons (`type="radio"`):** pick **one** option from a group — all radios in the same group **must share the exact same `name`** and carry distinct `value`s!
- **Checkboxes (`type="checkbox"`):** pick **zero or more** independent options.
- **Dropdown (`<select name="...">`):** wraps `<option value="...">Label</option>` choices.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Book Appointment</title>
</head>
<body>
  <form action="/book" method="post">
    <p><input type="email" name="email"></p>
    <p>
      <input type="radio" name="slot" value="am"> Morning
      <input type="radio" name="slot" value="pm"> Afternoon
    </p>
    <p>
      <select name="department">
        <option value="primary">Primary Care</option>
        <option value="lab">Lab Testing</option>
      </select>
    </p>
    <p><textarea name="notes" rows="3"></textarea></p>
    <button type="submit">Book</button>
  </form>
</body>
</html>
```

**What the browser renders (in reading order):**
- An email text box.
- Two circular radio buttons (**Morning**, **Afternoon**) where selecting one automatically unchecks the other because both share `name="slot"`.
- A dropdown menu defaulting to *Primary Care* (expanding to show *Lab Testing*).
- A 3-row resizable text area, followed by a **Book** button.

<!-- page -->

## Radio Grouping Trap

**Watch out:**
- **Giving radio buttons different `name` attributes:**
```html
<!-- BROKEN: different names let the user select BOTH Morning and Afternoon! -->
<input type="radio" name="morning" value="am"> Morning
<input type="radio" name="afternoon" value="pm"> Afternoon
```
Always use the **same `name`** (`name="slot"`) across mutually exclusive radio options.

## Key Points
- Radio buttons in one choice group must share the exact same `name` and have distinct `value`s.
- Use `<textarea>` for multi-line text and `<select>` + `<option>` for dropdown menus.
- Use `type="email"` for email addresses so mobile keyboards show `@` and browsers validate format.

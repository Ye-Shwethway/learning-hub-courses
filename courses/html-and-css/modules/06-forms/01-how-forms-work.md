# How HTML Forms Work

Forms collect input from visitors and send it to a server as **`name=value`** pairs. The **`<form>`** container carries two core attributes:
- **`action`** — the URL where the form data is sent (`/search`, `/appointments`).
- **`method`** — how it is sent:
  - **`get`** appends `name=value` pairs to the URL query string (`/search?q=flu`) — ideal for searches and bookmarkable filters.
  - **`post`** sends data inside the HTTP request body — required for creating records, messages, or sensitive data.

Every control you want submitted **must** have a **`name`** attribute, and a **`<button type="submit">`** triggers submission.

<!-- page -->

## Complete Worked Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Search Guides</title>
</head>
<body>
  <h1>Search Patient Guides</h1>
  <form action="/search" method="get">
    <input type="text" name="query" value="flu">
    <button type="submit">Search</button>
  </form>
</body>
</html>
```

**What the browser renders (in reading order):**
- **Search Patient Guides** (`<h1>`).
- A single-line text box pre-filled with `flu`, sitting right next to a clickable **Search** button.
- Clicking **Search** requests `/search?query=flu`.

<!-- page -->

## The Missing-`name` Silent Drop Trap

**Watch out:**
- **Forgetting `name` on an `<input>`:**
```html
<!-- BROKEN: no name attribute — browser submits NOTHING for this box! -->
<form action="/search" method="get">
  <input type="text" id="query">
  <button type="submit">Search</button>
</form>
```
`id` is for labels and CSS; **`name`** is what actually gets sent to the server!

## Key Points
- `<form action="..." method="get|post">` sets where and how form data is submitted.
- Use `get` for read-only searches and `post` for submitting/saving data.
- Every submitted form field must carry a `name` attribute.

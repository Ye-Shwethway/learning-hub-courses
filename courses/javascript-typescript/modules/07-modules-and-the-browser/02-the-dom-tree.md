# The DOM Tree: Reading and Updating Pages

When a browser loads your HTML from the HTML/CSS pack, it parses every tag into a live tree of JavaScript objects called the **DOM (Document Object Model)**:
- **`document.querySelector(".status")`** — finds the first element matching a CSS selector.
- **`el.textContent = "Open"`** — safely updates the text inside an element.
- **`el.classList.add("highlight")`** / **`.toggle("hidden")`** — applies CSS classes dynamically without touching inline styles.
- **`document.createElement("li")`** + **`parent.appendChild(li)`** — builds and inserts new elements on the fly.

<!-- page -->

## Complete Worked Example

```js
// Assuming HTML: <p id="status" class="badge">Closed</p>
const badge = document.querySelector("#status");
badge.textContent = "Open Now";
badge.classList.add("is-open");
```

**Resulting page state:**
- The `<p id="status">` element now reads **`Open Now`** instead of `Closed`.
- Its class attribute becomes `class="badge is-open"`, triggering the `.is-open` CSS rule (for example, switching the badge background to green).

<!-- page -->

## The `innerHTML` Security Trap

**Watch out:**
- **Injecting user input via `innerHTML` enables XSS (Cross-Site Scripting):**
```js
// BROKEN SECURITY: if userInput is "<img src=x onerror=alert(1)>", innerHTML executes it!
// el.innerHTML = userInput;
// RIGHT: textContent treats everything as harmless plain text!
el.textContent = userInput;
```

## Key Points
- `document.querySelector(cssSelector)` reuses the exact CSS selectors you learned in HTML/CSS.
- Always prefer `el.textContent` over `el.innerHTML` when inserting dynamic text.
- Toggle visual state cleanly with `el.classList.add` / `.remove` / `.toggle`.

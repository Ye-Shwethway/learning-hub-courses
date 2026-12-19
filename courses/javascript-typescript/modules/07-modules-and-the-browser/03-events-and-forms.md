# Events, Forms, and a Gentle Event-Loop Intro

Browsers respond to user actions (**events**: `"click"`, `"input"`, `"submit"`) via **`el.addEventListener(eventName, handler)`**. When intercepting an HTML `<form>` submission in JavaScript, call **`event.preventDefault()`** so the browser does not reload the entire page before your handler validates and processes the form!

### Gentle Intro to the Event Loop (Callbacks & Timers)
JavaScript runs on **one thread**. Functions like `setTimeout(cb, 0)` do **not** pause the current code — they schedule `cb` in the event queue to run *after* the current synchronous code finishes!

<!-- page -->

## Complete Worked Example

```js
console.log("A: form submitted");
setTimeout(() => console.log("B: timer callback runs AFTER current code"), 0);
console.log("C: synchronous validation finished");
```

**Console output:**
```text
A: form submitted
C: synchronous validation finished
B: timer callback runs AFTER current code
```

Notice `A` → **`C`** → **`B`**! Even with a `0ms` delay, `setTimeout` waits until the synchronous stack (`A` and `C`) finishes.

<!-- page -->

## Form Reload & Event-Loop Traps

**Watch out:**
- **Forgetting `event.preventDefault()` on a `"submit"` listener:** Without it, the browser immediately reloads/navigates away and wipes out your JS state!
- **Expecting `setTimeout(fn, 0)` to run inline before the next line:** Callbacks scheduled by timers or events ALWAYS run *after* all synchronous code in the current turn finishes.

## Key Points
- Attach handlers with `el.addEventListener("submit", (e) => { e.preventDefault(); ... })`.
- `event.preventDefault()` stops default page reloads on form submission.
- Scheduled callbacks (`setTimeout`, event handlers) run on the event loop *after* synchronous code completes.

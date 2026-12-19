# Throwing and Catching Exceptions

When a function receives impossible input (like dividing by zero or a negative dosage), signal the failure cleanly with **`throw new Error("clear message")`**. Callers can intercept expected failures with **`try { ... } catch (err) { ... } finally { ... }`**:
- `try` runs the risky code.
- `catch (err)` runs **only** if an exception was thrown (`err.message` holds the description).
- `finally` runs **always** (success or failure), ideal for cleanup.

<!-- page -->

## Complete Worked Example

```js
function parseJsonSafe(raw, fallback) {
  try {
    return JSON.parse(raw);
  } catch (err) {
    return fallback;
  }
}

console.log(parseJsonSafe('{"ok":true}', null));
console.log(parseJsonSafe('{bad json}', { ok: false }));
```

**Console output:**
```text
{ ok: true }
{ ok: false }
```

<!-- page -->

## Swallowing Errors Trap

**Watch out:**
- **Empty `catch (err) {}` blocks hide real bugs:**
```js
// BROKEN: silently swallows EVERY error, even a typo like JSON.prase!
try {
  // risky work
} catch (err) {}
```
Always return a deliberate fallback, log the error, or re-throw unexpected exceptions!

## Key Points
- Raise failures with `throw new Error("...")` (not raw strings) so you preserve a stack trace.
- Wrap fallible boundaries like `JSON.parse` in `try { ... } catch (err) { ... }`.
- Never write empty `catch {}` blocks that hide unexpected crashes.

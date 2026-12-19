# Strings and Template Literals

Strings can use single quotes (`'hi'`), double quotes (`"hi"`), or **backticks** (`` `hi` ``). Backtick strings are **template literals** — they interpolate any JavaScript expression inside **`${...}`** (just like Python f-strings or Dart `${...}`) and support multi-line text naturally.

Strings are **immutable** and come with handy built-in methods: `.trim()`, `.toLowerCase()`, `.toUpperCase()`, `.includes(sub)`, `.slice(start, end)`, and `.length`.

<!-- page -->

## Complete Worked Example

```js
const patient = "  Aung Kyaw  ";
const clean = patient.trim();
const tempC = 37.8;
console.log(`Patient: ${clean} (${clean.length} chars)`);
console.log(`Status: ${tempC >= 37.5 ? "Fever" : "Normal"}`);
```

**Console output:**
```text
Patient: Aung Kyaw (9 chars)
Status: Fever
```

<!-- page -->

## Quote & Immutability Traps

**Watch out:**
- **Using `${...}` inside single or double quotes:**
```js
const name = "Su";
console.log("Hello ${name}");  // Hello ${name}  <-- NOT interpolated!
console.log(`Hello ${name}`);  // Hello Su       <-- backticks required!
```
- **Forgetting that `.trim()` returns a new string:** Calling `patient.trim();` without assigning the result leaves `patient` unchanged!

## Key Points
- Use backtick template literals (`` `Hi ${name}` ``) for string interpolation.
- String methods (`.trim()`, `.toUpperCase()`, `.slice()`) never mutate the original string; they return a new string.

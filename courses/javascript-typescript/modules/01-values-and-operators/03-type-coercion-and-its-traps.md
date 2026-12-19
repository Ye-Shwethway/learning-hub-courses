# Type Coercion and Its Traps

JavaScript tries to be "helpful" by automatically converting types (**implicit coercion**). That convenience causes some of the most infamous bugs in programming:
- **`+`** concatenates if *either* side is a string (`"5" + 1 === "51"`), while **`-`** converts strings to numbers (`"5" - 1 === 4`)!
- **Loose equality (`==`)** coerces both sides before comparing. **Strict equality (`===`)** checks BOTH type and value with zero coercion — **always use `===` and `!==`!**

Convert types explicitly with **`Number(x)`**, **`String(x)`**, and **`Boolean(x)`** (and guard `Number.isNaN(n)` when parsing user input).

<!-- page -->

## Complete Worked Example

```js
console.log("5" + 1);           // string concatenation
console.log("5" - 1);           // numeric subtraction
console.log(Number("5") + 1);   // explicit conversion
console.log("5" === 5);         // strict equality
```

**Console output:**
```text
51
4
6
false
```

<!-- page -->

## The `==` Coercion Minefield

**Watch out:**
- **Loose equality (`==`) produces shocking `true` results:**
```js
console.log("5" == 5);      // true  (string coerced to number)
console.log("" == false);   // true  (both coerced to 0!)
console.log(0 == "");       // true  (empty string coerced to 0!)
console.log(null == undefined); // true
// With strict equality ===, EVERY one of these is cleanly false:
console.log("5" === 5, "" === false, 0 === ""); // false false false
```
Always default to `===` and `!==`, and convert strings explicitly with `Number(str)`.

## Key Points
- Always use strict equality (`===`, `!==`), never loose equality (`==`, `!=`).
- `+` with any string operand concatenates; convert explicitly with `Number(x)` before adding.
- Check failed numeric conversions with `Number.isNaN(val)`.

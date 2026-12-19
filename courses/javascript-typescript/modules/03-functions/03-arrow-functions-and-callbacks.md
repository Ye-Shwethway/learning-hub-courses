# Arrow Functions and Callbacks

**Arrow functions** (`(x) => x * 2`) are compact function expressions ideal for passing as **callbacks** (functions passed as arguments to other functions):
- Single-expression body without `{}` returns implicitly: `const square = (n) => n * n;`.
- Multi-line body with `{ ... }` requires an explicit `return`.
- Functions are first-class values in JavaScript — you can store them in variables, pass them to other functions, and return them.

<!-- page -->

## Complete Worked Example

```js
function applyTwice(fn, value) {
  return fn(fn(value));
}

const double = (n) => n * 2;
console.log(applyTwice(double, 3));
console.log(applyTwice((s) => `${s}!`, "Hi"));
```

**Console output:**
```text
12
Hi!!
```

<!-- page -->

## Returning an Object Literal from an Arrow Function

**Watch out:**
- **Curly braces `{}` look like a function block, not an object literal:**
```js
const bad = (id) => { id: id };    // returns undefined! ({} parsed as block!)
const good = (id) => ({ id: id }); // wraps object in () -> { id: 1 }
console.log(bad(1), good(1));      // undefined { id: 1 }
```

## Key Points
- Arrow functions `(a, b) => a + b` have implicit return when written without `{}`.
- Wrap returned object literals in parentheses: `(x) => ({ x })`.
- Passing a function as an argument (**callback**) powers array methods and browser events.

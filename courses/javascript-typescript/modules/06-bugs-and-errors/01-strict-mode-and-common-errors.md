# Strict Mode and Common Runtime Errors

Putting **`"use strict";`** at the top of a JS file (automatic in ES modules and TypeScript) turns silent mistakes into immediate, loud errors. Three runtime errors account for most JavaScript bugs:
- **`ReferenceError`:** reading or assigning an undeclared variable (`countt = 5` in strict mode).
- **`TypeError`:** calling a non-function or reading a property of `null`/`undefined` (`user.name` when `user` is `null`).
- **`RangeError`:** invalid numeric range (e.g. `new Array(-1)` or infinite recursion).

Use **optional chaining (`user?.address?.city`)** paired with `??` to read nested properties safely when an intermediate object might be `null` or `undefined`.

<!-- page -->

## Complete Worked Example

```js
"use strict";

function getCity(patient) {
  return patient?.address?.city ?? "Unknown";
}

console.log(getCity({ address: { city: "Yangon" } }));
console.log(getCity({}));
console.log(getCity(null));
```

**Console output:**
```text
Yangon
Unknown
Unknown
```

<!-- page -->

## Sloppy-Mode Global Leak Trap

**Watch out:**
- **Forgetting `"use strict";` hides typos as global variables:**
```js
// Without "use strict":
// let total = 0;
// totla = 5;   // silently creates window.totla = 5 while total stays 0!
// With "use strict": throws ReferenceError: totla is not defined immediately!
```

## Key Points
- `"use strict";` catches accidental global assignments immediately as `ReferenceError`.
- `TypeError` most commonly comes from reading a property on `null` or `undefined`.
- Guard nested property chains with `?.` and `??`.

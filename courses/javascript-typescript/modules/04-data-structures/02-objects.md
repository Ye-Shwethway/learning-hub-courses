# Objects, Methods, and `this`

JavaScript **objects** map string keys to values: `{ name: "Gauze", price: 4.25 }`. Access properties via dot notation (`item.name`) or bracket notation (`item[key]` when the key is in a variable). Inspect keys/entries with **`Object.keys(obj)`**, **`Object.values(obj)`**, and **`Object.entries(obj)`**, and create a non-mutating updated copy with object spread **`{ ...obj, price: 5.00 }`**.

When a function is stored on an object as a **method**, **`this`** refers to the object the method was called on (`item.label()`).

<!-- page -->

## Complete Worked Example

```js
const item = {
  name: "Gauze",
  price: 4.25,
  label() {
    return `${this.name}: $${this.price}`;
  },
};

const discounted = { ...item, price: 3.50 };
console.log(item.label());
console.log(discounted.label());
```

**Console output:**
```text
Gauze: $4.25
Gauze: $3.5
```

<!-- page -->

## Detached `this` & Object Mutation Traps

**Watch out:**
- **Detaching a method loses `this`:**
```js
const fn = item.label;
// Calling fn() without `item.` makes `this` undefined (in strict mode) or global!
// console.log(fn()); // undefined: $undefined (or TypeError in strict mode)
```
- **Mutating a shared object reference:** `const copy = item; copy.price = 1;` changes `item.price` too — always copy with `{ ...item, price: 1 }`.

## Key Points
- Use `obj.prop` for fixed keys and `obj[keyVar]` for dynamic keys.
- Copy and update objects immutably with `{ ...obj, updatedKey: newVal }`.
- Inside a method `obj.fn()`, `this` refers to `obj`; detaching `fn` loses `this`.

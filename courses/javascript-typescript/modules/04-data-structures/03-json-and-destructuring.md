# JSON and Destructuring

**Destructuring** unpacks properties from objects (`const { name, price } = item;`) or positions from arrays (`const [first, second] = pair;`) in one clean line, with optional defaults (`const { stock = 0 } = item;`).

**JSON (JavaScript Object Notation)** is the universal text format for saving and sending data:
- **`JSON.stringify(obj)`** turns a JS value into a JSON string.
- **`JSON.parse(str)`** turns a JSON string back into a fresh JS object/array.

<!-- page -->

## Complete Worked Example

```js
const raw = '{"name":"Thermometer","price":14.5}';
const item = JSON.parse(raw);
const { name, price, stock = 0 } = item;
console.log(`${name}: $${price} (stock ${stock})`);
console.log(JSON.stringify({ name, stock }));
```

**Console output:**
```text
Thermometer: $14.5 (stock 0)
{"name":"Thermometer","stock":0}
```

<!-- page -->

## JSON Syntax Trap

**Watch out:**
- **Single quotes or trailing commas in JSON:**
```js
// BROKEN: JSON requires double quotes on keys & strings and forbids trailing commas!
// JSON.parse("{'name': 'Mask',}");  // SyntaxError!
```
Valid JSON always uses double quotes (`"name"`) and no trailing commas.

## Key Points
- Destructure objects with `const { a, b = defaultVal } = obj` and arrays with `const [x, y] = arr`.
- Use `JSON.parse(str)` to read JSON text and `JSON.stringify(val)` to serialize to JSON text.

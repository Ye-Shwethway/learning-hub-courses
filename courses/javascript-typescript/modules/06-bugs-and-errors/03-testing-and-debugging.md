# Testing Pure Functions and Edge Cases

Code that is easy to test is almost always **pure**: given the same inputs, it always returns the same output and mutates nothing outside itself. Whenever you write a helper, test both the **happy path** and **boundary edge cases**:
- Empty arrays (`[]`) and empty strings (`""`)
- Zero (`0`) and negative numbers
- Single-element collections (`[42]`)

<!-- page -->

## Complete Worked Example

```js
function clamp(value, min, max) {
  if (value < min) return min;
  if (value > max) return max;
  return value;
}

const cases = [
  [clamp(5, 0, 10), 5],
  [clamp(-3, 0, 10), 0],
  [clamp(99, 0, 10), 10],
];
for (const [got, exp] of cases) {
  console.log(got === exp ? "PASS" : `FAIL: ${got} !== ${exp}`);
}
```

**Console output:**
```text
PASS
PASS
PASS
```

<!-- page -->

## Happy-Path-Only Trap

**Watch out:**
- **Testing only non-empty inputs hides division-by-zero / `NaN` bugs:**
```js
function badAvg(nums) {
  return nums.reduce((a, b) => a + b, 0) / nums.length;
}
console.log(badAvg([10, 20])); // 15 (looks fine!)
console.log(badAvg([]));       // NaN! (0 / 0)
```
Always guard `if (nums.length === 0) return 0;` and write a test case for `[]`.

## Key Points
- Pure functions (no hidden state or mutation) are effortless to test and debug.
- Always test edge cases (`[]`, `0`, negatives, boundaries), not just one typical input.

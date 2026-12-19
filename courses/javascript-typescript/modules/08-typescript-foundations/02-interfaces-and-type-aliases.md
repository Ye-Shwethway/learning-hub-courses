# Interfaces, Optional Properties, and Type Aliases

An **`interface`** describes the exact shape of an object:
- Mark optional fields with **`?`** (`notes?: string` means `string | undefined`).
- Mark immutable fields with **`readonly`** (`readonly id: number`).

A **`type` alias** can name any type — including **literal unions** (`export type Priority = "low" | "normal" | "urgent";`), which catch misspelled strings like `"urgnet"` at compile time!

<!-- page -->

## Complete Worked Example

```ts
export type Priority = "low" | "normal" | "urgent";

export interface Ticket {
  readonly id: number;
  title: string;
  priority: Priority;
  notes?: string;
}

export function formatTicket(t: Ticket): string {
  const note = t.notes ?? "No notes";
  return `#${t.id} [${t.priority.toUpperCase()}] ${t.title} — ${note}`;
}

console.log(formatTicket({ id: 1, title: "Lab printer", priority: "urgent" }));
```

**Console output:**
```text
#1 [URGENT] Lab printer — No notes
```

<!-- page -->

## Optional Property Trap

**Watch out:**
- **Calling string methods directly on an optional `notes?: string` field:**
```ts
// COMPILE ERROR under --strict: 't.notes' is possibly 'undefined'!
// function bad(t: Ticket): string { return t.notes.toUpperCase(); }
// RIGHT: narrow or supply a default with ??
function good(t: Ticket): string { return (t.notes ?? "").toUpperCase(); }
```

## Key Points
- Use `interface` for object shapes, `?` for optional fields, and `readonly` for fields that must not be mutated.
- Use `type` aliases for literal unions (`"low" | "normal" | "urgent"`) so typos fail at compile time.

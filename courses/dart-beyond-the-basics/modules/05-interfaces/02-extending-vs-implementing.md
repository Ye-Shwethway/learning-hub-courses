# Extending vs Implementing & Multiple Interfaces

Key differences between `extends` and `implements`:

| Feature | `extends` | `implements` |
| :--- | :--- | :--- |
| Inherits method bodies & fields | Yes | No — you must implement every public member |
| How many allowed? | Only **one** superclass | **Multiple** interfaces (`implements A, B`) |
| `super` calls | Allowed | Not allowed for implemented interfaces |

## Dependency Inversion in Practice

By accepting an interface (`NoteRepository`) in a service constructor rather than constructing a concrete database directly, you can swap in an in-memory fake during unit tests and a real database in production without touching business logic.

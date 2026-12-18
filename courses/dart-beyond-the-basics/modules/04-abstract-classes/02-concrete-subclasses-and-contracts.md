# Concrete Subclasses & Abstract Contracts

Even though you cannot write `Animal()`, you **can** use `Animal` as a variable type, parameter type, or return type:

```dart
Animal pet = Platypus();
pet.eat();
```

Notice what happens when you treat a concrete object through its abstract type: the caller only sees the members declared on `Animal`, not extra methods specific to `Platypus` — unless the caller explicitly checks or casts. This keeps calling code decoupled from concrete details.

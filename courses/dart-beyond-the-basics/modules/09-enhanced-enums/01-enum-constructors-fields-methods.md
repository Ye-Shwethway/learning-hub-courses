# Enum Constructors, Fields & Methods

In *Dart Fundamentals*, enums were simple lists of named constants (`enum Weather { sunny, snowy }`). Dart's **enhanced enums** can act like immutable classes: they can hold `final` fields, `const` constructors, getters, and methods!

```dart
enum TrafficLight {
  green('Go!'),
  yellow('Slow down!'),
  red('Stop!');

  const TrafficLight(this.message);
  final String message;

  bool get canDrive => this != TrafficLight.red;
}

print(TrafficLight.green.message); // Go!
```

Rules for enhanced enums:
- Every field must be `final`.
- Generative constructors must be `const`.
- The enum value list must end with a semicolon `;` before any members.

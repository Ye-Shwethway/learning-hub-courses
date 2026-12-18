# Classes, Objects & Methods

A **class** is a blueprint that bundles related data (**fields**) and behavior
(**methods**) into a single custom type. An **object** is a concrete instance
created from that blueprint.

## Defining a class

```dart
class Book {
  String title = '';
  int pages = 0;

  String summary() => '$title ($pages pages)';

  @override
  String toString() => 'Book(title: $title, pages: $pages)';
}
```

When you pass an object to `print(book)`, Dart calls its `toString()` method.
Overriding `toString()` turns the default `Instance of 'Book'` into readable
diagnostic output.

## Cascade notation (`..`)

Cascade notation lets you set multiple properties or call multiple methods on
the same object without repeating its variable name:

```dart
final book = Book()
  ..title = 'Dart Guide'
  ..pages = 240;
```

## Key points

- Classes combine state (fields/properties) and behavior (methods).
- Override `toString()` to control how an object formats when printed.
- Use `..` (cascade) to perform a sequence of operations on the same instance.

# OOP Inheritance: Book Hierarchy

A base `Book` class with two subclasses, `PaperBook` and `AudioBook`, demonstrating inheritance, encapsulation via `@property`, and polymorphism.

## Approach
`PaperBook` and `AudioBook` inherit shared attributes (`name`, `author`, `price`) from `Book` via `super().__init__()`, and each adds its own validated attribute (`pages` or `duration`). All attributes are protected (`_name`, `_price`, etc.) and exposed through properties with setters that raise `TypeError` for wrong types and `ValueError` for invalid values. Each class overrides `__str__` to produce a description specific to its type — the same `print(book)` call produces different output depending on the subclass.

## How to run

## Result
Prints a description of each book type, then demonstrates validation by triggering a `ValueError` (negative page count) and a `TypeError` (non-numeric duration).

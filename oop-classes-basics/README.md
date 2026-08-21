# OOP Basics: Car, Laptop, Kettle

Three independent classes (`Car`, `Laptop`, `Kettle`) demonstrating encapsulation, input validation, and documented behavior.

## Approach
Each class validates its constructor and method arguments, raising `ValueError` with a descriptive message on invalid input (e.g. negative quantities, out-of-range values). Every method is documented with a docstring following the Sphinx/reST convention (`:param`, `:return`, `:raise`), and constructor examples are verified with `doctest`.

## How to run

## Result
`classes.py` confirms all doctest examples pass silently (no `doctest.testmod()` output means success). `main.py` prints the specific `ValueError` message triggered by each invalid call, showing that validation works as intended.

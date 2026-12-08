# Employee Class

A small Python class that models an employee with a validated name, level, and salary, using properties and setters to enforce the rules.

## Attributes

| Attribute | Type | Rules |
|-----------|------|-------|
| `name` | `str` | Must be a string, otherwise `TypeError`. |
| `level` | `str` | Must be a string and a key of `_base_salaries`. Can only be changed to a different, equal-or-higher level (promotion). |
| `salary` | `int` or `float` | Must be a number and not lower than the base salary of the current level. |

## Class data

```python
_base_salaries = {
    'trainee': 1000,
    'junior': 2000,
    'mid-level': 3000,
    'senior': 4000,
}
```

This class-level dictionary is the single source of truth for valid levels and their minimum salaries.

## How it works

- **`__init__`** assigns through the setters (`self.name = name`, `self.level = level`), so validation lives in one place and runs on creation too.
- **`level` setter** checks, in order:
  1. The value is a `str` (`TypeError`).
  2. The value is a valid level (`ValueError`).
  3. If `_level` already exists (checked with `hasattr`, so it is skipped during initialization):
     - the new level isn't the current one (`ValueError`)
     - the new level's base salary isn't lower than the current one's (`ValueError`, "Cannot change to lower level.")

  Then it stores `_level` and resets `salary` to the new level's base salary.
- **`salary` setter** checks that the value is a number and not below the current level's base salary. The error message includes the minimum, formatted to two decimals.
- **`__str__` / `__repr__`** give a readable (`Charlie Brown: trainee`) and an unambiguous (`Employee('Charlie Brown', 'trainee')`) representation.

## Example

```python
charlie_brown = Employee('Charlie Brown', 'trainee')
print(charlie_brown)                                  # Charlie Brown: trainee
print(f'Base salary: ${charlie_brown.salary:.2f}')    # Base salary: $1000.00

charlie_brown.level = 'junior'                        # promotion
print(charlie_brown)                                  # Charlie Brown: junior
print(f'Base salary: ${charlie_brown.salary:.2f}')    # Base salary: $2000.00

charlie_brown.salary = 2550.5                         # valid raise (>= 2000)
print(f"New salary: ${charlie_brown.salary:.2f}")     # New salary: $2550.50
```

## Things to note

- **Order matters in the `level` setter:** `_level` must be set before `self.salary = ...`, because the salary setter reads `self.level`.
- **A promotion resets salary to the new base.** Any raise given before the promotion is overwritten.
- **Invalid assignments fail loudly**, for example `charlie_brown.level = 'trainee'` after promotion raises `ValueError`, and `charlie_brown.salary = 500` raises `ValueError`.
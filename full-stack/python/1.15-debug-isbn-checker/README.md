# ISBN Validator: Bug Fixes

The program asks for an ISBN and its length (e.g. `1530051126,10`) and checks whether the last digit (the check digit) is correct. The calculation functions already work. All bugs are in `main()` and `validate_isbn()`.

## In `main()`

| Bug | Fix |
|-----|-----|
| `IndentationError`: lines under `if`/`else` not indented | Indent them |
| No comma gives `IndexError` on `values[1]` | `except IndexError:` print `Enter comma-separated values.` and `return` |
| Non-numeric length gives `ValueError` on `int(values[1])` | `except ValueError:` print `Length must be a number.` and `return` |

```python
try:
    isbn = values[0]
    length = int(values[1])
except IndexError:
    print('Enter comma-separated values.')
    return
except ValueError:
    print('Length must be a number.')
    return
```

`return` ends the program so later lines don't crash on missing variables.

## In `validate_isbn()`

| Bug | Fix |
|-----|-----|
| `len(isbn, length)` gives `TypeError` | `len(isbn)` |
| `isbn[0:length]` includes the check digit (off-by-one) | `isbn[0:length - 1]` |
| `isbn[length]` gives `IndexError` | `isbn[length - 1]` |
| Letters or hyphens in the main digits give `ValueError` | Wrap the `int()` conversion in `try`/`except ValueError` and print `Invalid character was found.` |

```python
main_digits = isbn[0:length - 1]
given_check_digit = isbn[length - 1]
try:
    main_digits_list = [int(digit) for digit in main_digits]
except ValueError:
    print('Invalid character was found.')
    return
```

## Last step

Comment out the `main()` call at the bottom so the tests can run:

```python
# main()
```

## Quick tests

| Input | Expected output |
|-------|-----------------|
| `1530051126,10` | `Valid ISBN Code.` |
| `9781530051120,13` | `Valid ISBN Code.` |
| `1530051125,10` | `Invalid ISBN Code.` |
| `1530051126,13` | `ISBN-13 code should be 13 digits long.` |
| `15-0051126,10` | `Invalid character was found.` |
| `1530051126,9` | `Length should be 10 or 13.` |
| `1530051125,A` | `Length must be a number.` |
| `1530051125` | `Enter comma-separated values.` |
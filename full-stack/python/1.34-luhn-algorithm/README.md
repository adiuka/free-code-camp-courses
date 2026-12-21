# Luhn Algorithm

A checksum formula used to validate identification numbers like credit card numbers.

## Steps

1. Starting from the **right**, skip the check digit (the last digit), then double every other digit.
2. If a doubled value is greater than `9`, add its digits together (or subtract `9`).
3. Sum all the digits, including the check digit.
4. If the total is a multiple of `10` (`total % 10 == 0`), the number is valid.

## Example: `453914881`

```
Account number      4   5   3   9   1   4   8   8   1
Double every other  4  10   3  18   1   8   8  16   1
Sum 2-digit values  4   1   3   9   1   8   8   7   1
```

Sum: `4 + 1 + 3 + 9 + 1 + 8 + 8 + 7 + 1 = 42`

`42 % 10 != 0`, so the number is **invalid**.

## Solution

```python
def verify_card_number(card_number):
    cleaned = ''.join(ch for ch in card_number if ch.isdigit())

    # Reversed, so index 0 is the check digit
    cleaned_array = [int(n) for n in cleaned][::-1]
    for i in range(1, len(cleaned_array), 2):
        doubled_digit = cleaned_array[i] * 2
        if doubled_digit >= 10:
            cleaned_array[i] = sum([int(n) for n in str(doubled_digit)])
        else:
            cleaned_array[i] = doubled_digit

    if sum(cleaned_array) % 10 == 0:
        return 'VALID!'
    else:
        return 'INVALID!'
```

## Key Points

- **Count from the right.** Looping left to right only works for odd-length numbers. Reversing the digits first makes it work for any length.
- **Strip spaces and dashes** before processing, since card numbers often include them.
- **Use `%`, not `**`.** `%` gives the remainder; `**` is exponentiation.
- **Match the expected return values.** Check whether the tests want `True`/`False` or strings like `'VALID!'`.
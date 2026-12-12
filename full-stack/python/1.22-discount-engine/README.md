# Discount Calculator

A small Python workshop project that finds the best price for a product using interchangeable discount strategies (the Strategy pattern).

## How it works

- **`Product`**: holds a `name` and `price`.
- **`DiscountStrategy`**: abstract base class with two methods:
  - `is_applicable(product, user_tier)`: whether the discount applies.
  - `apply_discount(product)`: the discounted price.
- **Strategies**:
  | Class | Applies when | Discount |
  |---|---|---|
  | `PercentageDiscount(percent)` | `percent <= 70` | `percent`% off |
  | `FixedAmountDiscount(amount)` | `amount` is less than 90% of the price | `amount` off |
  | `PremiumUserDiscount()` | user tier is `premium` (case-insensitive) | 20% off |
- **`DiscountEngine`**: starts with the full price, collects the price from every applicable strategy, and returns the lowest.

## Usage

```bash
python main.py
```

```python
product = Product('Wireless Mouse', 50.0)
engine = DiscountEngine([
    PercentageDiscount(10),
    FixedAmountDiscount(5),
    PremiumUserDiscount(),
])
print(engine.calculate_best_price(product, 'Premium'))  # 40.0
```

## Example output

```
Best price for Wireless Mouse for Premium user: $40.00
```

With a `'Standard'` user, the premium discount is skipped and the result is `$45.00`.

## Adding a new discount

Subclass `DiscountStrategy`, implement `is_applicable` and `apply_discount`, then pass an instance to `DiscountEngine`. No changes to the engine are needed.
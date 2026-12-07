# Budget App

A small Python budget tracker. Create spending categories, move money between them, and see where it's going with a text bar chart.

## `Category`

| Method | Description |
| --- | --- |
| `deposit(amount, description='')` | Adds a deposit to the ledger. |
| `withdraw(amount, description='')` | Adds a withdrawal (stored as a negative amount). Returns `False` if funds are insufficient. |
| `get_balance()` | Returns the current balance from all ledger entries. |
| `transfer(amount, receiver)` | Moves money to another category. Returns `True` on success, `False` if funds are insufficient. |
| `check_funds(amount)` | Returns `True` if `amount` is within the current balance. |
| `__str__()` | Returns a formatted ledger: a 30-character title, one line per entry, and a total. |

## `create_spend_chart(categories)`

Returns a bar chart string showing each category's share of total spending, based on withdrawals only and rounded down to the nearest 10%. Category names are written vertically under the bars. Works with up to four categories.

## Example

```python
food = Category('Food')
clothing = Category('Clothing')

food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
food.transfer(50, clothing)

print(food)
print(create_spend_chart([food, clothing]))
```

Output of `print(food)`:

```
*************Food*************
initial deposit        1000.00
groceries               -10.15
restaurant and more foo -15.89
Transfer to Clothing    -50.00
Total: 923.96
```

## Notes

- Ledger entries are dictionaries: `{'amount': float, 'description': str}`.
- Descriptions are truncated to 23 characters when printed.
- Transfers are not counted as spending in the chart only if you exclude them yourself; as written, they appear as withdrawals.
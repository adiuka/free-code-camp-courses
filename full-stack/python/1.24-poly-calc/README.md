# Rectangle & Square Classes

A small Python exercise in classes and inheritance. `Rectangle` holds the core logic, and `Square` subclasses it.

## Rectangle

Stores `width` and `height`.

| Method | What it does |
|---|---|
| `set_width(w)` / `set_height(h)` | Update one dimension |
| `get_area()` | `width * height` |
| `get_perimeter()` | `2 * (width + height)` |
| `get_diagonal()` | `math.sqrt(width**2 + height**2)` |
| `get_picture()` | Rows of `*`, one `\n` per line; returns `Too big for picture.` if width or height > 50 |
| `get_amount_inside(shape)` | `(width // shape.width) * (height // shape.height)`, no rotation |
| `__str__()` | `Rectangle(width=3, height=6)` |

## Square

Subclasses `Rectangle` and passes the side length to `super().__init__(side, side)`.

- `__str__()` returns `Square(side=5)`.
- `set_side(n)` sets both `width` and `height`.
- `set_width()` and `set_height()` are overridden to call `set_side()`, so a square always stays square.

## Bugs fixed along the way

1. **`sqrt` not defined**: use `math.sqrt`, since only the module was imported.
2. **`NameError` in `get_picture`**: `width` and `height` need the `self.` prefix.
3. **Picture on one line**: each row needs `"\n"`, i.e. `("*" * self.width + "\n") * self.height`.
4. **`self.side` didn't exist**: `Square.__str__` must use `self.width`.
5. **Test 16 failed**: inherited setters changed only one dimension, so `Square` had to override them.

## Example run

```python
rect = Rectangle(10, 5)
rect.get_area()          # 50
rect.set_height(3)
rect.get_perimeter()     # 26
print(rect)              # Rectangle(width=10, height=3)

sq = Square(9)
sq.get_area()            # 81
sq.set_side(4)
sq.get_diagonal()        # ~5.657
print(sq)                # Square(side=4)

rect.set_height(8)
rect.set_width(16)
rect.get_amount_inside(sq)   # (16 // 4) * (8 // 4) = 8
```

## Key takeaways

- Use `super().__init__()` to reuse parent setup.
- Override inherited methods when a subclass has extra rules (a square's sides must stay equal).
- Use `//` when counting whole items that fit.
- Always use `self.` for instance attributes.
# Planet Class in Python

A small exercise covering input validation, instance methods, and `__str__`.

## What it does

The `Planet` class stores a planet's name, type, and host star, and validates its inputs when created.

| Check | Error raised | Message |
|---|---|---|
| Any argument is not a `str` | `TypeError` | `name, planet type, and star must be strings` |
| Any argument is empty or whitespace only | `ValueError` | `name, planet_type, and star must be non-empty strings` |

`TypeError` is for the wrong *type*; `ValueError` is for the right type with an unacceptable *value*.

## Code

```python
class Planet:
    def __init__(self, name, planet_type, star):
        if not isinstance(name, str) or not isinstance(planet_type, str) or not isinstance(star, str):
            raise TypeError('name, planet type, and star must be strings')

        if not name.strip() or not planet_type.strip() or not star.strip():
            raise ValueError('name, planet_type, and star must be non-empty strings')

        self.name = name
        self.planet_type = planet_type
        self.star = star

    def orbit(self):
        return f'{self.name} is orbiting around {self.star}...'

    def __str__(self):
        return f'Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}'


planet_1 = Planet('Earth', 'Terrestrial', 'Sun')
planet_2 = Planet('Kepler-452b', 'Super-Earth', 'Kepler-452')
planet_3 = Planet('HD 189733 b', 'Hot Jupiter', 'HD 189733')

print(planet_1)
print(planet_2)
print(planet_3)

print(planet_1.orbit())
print(planet_2.orbit())
print(planet_3.orbit())
```

## Output

```
Planet: Earth | Type: Terrestrial | Star: Sun
Planet: Kepler-452b | Type: Super-Earth | Star: Kepler-452
Planet: HD 189733 b | Type: Hot Jupiter | Star: HD 189733
Earth is orbiting around Sun...
Kepler-452b is orbiting around Kepler-452...
HD 189733 b is orbiting around HD 189733...
```

## Key takeaways

- **Instance methods need `self`.** Without it, Python passes the instance as an unexpected argument and the method breaks.
- **Use `self.attribute` inside methods.** Bare names like `name` or `star` are not defined there; they only exist inside `__init__`.
- **`__str__` controls what `print(obj)` shows.**
- **Validate type first, then value.** Check `isinstance` before calling `.strip()`, so non-strings raise a clear `TypeError` instead of an `AttributeError`.
- **`or` vs `and`.** Use `or` to detect *any* bad argument; use `all()` or `and` to confirm *every* argument is good.
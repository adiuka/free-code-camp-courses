# GameCharacter

A small class for a game character with a name, health, mana, and level.

## Attributes

| Attribute | Default | Notes |
|-----------|---------|-------|
| `name`    | (given) | Read-only |
| `health`  | 100     | Clamped to 0-100 |
| `mana`    | 50      | Clamped to 0-50 |
| `level`   | 1       | Read-only; changed via `level_up()` |

## `level_up()`

Increases the level by 1, fully restores health and mana, and prints `<name> leveled up to <level>!`.

The original code had a typo (`leveld`). Fixed version:

```python
def level_up(self):
    self._level += 1
    self.health = 100
    self.mana = 50
    print(f'{self._name} leveled up to {self._level}!')
```

## `__str__()`

Returns a multi-line summary of the character:

```python
def __str__(self):
    return (f'Name: {self._name}\n'
            f'Level: {self._level}\n'
            f'Health: {self._health}\n'
            f'Mana: {self._mana}')
```

## Example

```python
kratos = GameCharacter('Kratos')
print(kratos)
kratos.level_up()
```

Output:

```
Name: Kratos
Level: 1
Health: 100
Mana: 50
Kratos leveled up to 2!
```
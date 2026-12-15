# HashTable Exercise: Instructions

## Goal

Build a simplified **hash table** from scratch. A hash table stores key-value pairs and finds a value quickly by its key. Python's built-in `dict` is a hash table; this exercise recreates the idea by hand.

## How it works

1. **Hash:** turn a key into a number. Here, the number is the sum of the Unicode code points of its characters (`"dog"` → `100 + 111 + 103 = 314`).
2. **Store:** use that number as the key in `self.collection`. Its value is a nested dictionary holding the real key-value pairs.
3. **Retrieve:** hash the key again, go to that slot, and pick the key out of the nested dictionary.

Different keys can produce the same hash (`"dog"` and `"god"` both give `314`). This is a **collision**. The nested dictionary keeps colliding keys separate:

```python
{314: {"dog": "Rex", "god": "Zeus"}}
```

## Requirements

| Method | Behavior |
|---|---|
| `hash(string)` | Return the sum of `ord(char)` for every character in the string. |
| `add(key, value)` | Hash the key. Store `{key: value}` in `collection[hash]`. If the hash already exists, add to the existing nested dictionary. |
| `remove(key)` | Hash the key. Delete **only that key** from the nested dictionary. |
| `lookup(key)` | Hash the key. Return the value for that key, or `None` if it doesn't exist. |

## Issues in your current code

Your latest version is close. Two things still need fixing:

1. **Typo in `__init__`:** `self.collention` should be `self.collection`. Every other method uses `self.collection`, so right now `add` raises an `AttributeError`. (If your tests expect the `collention` spelling, use it everywhere instead.)
2. **`remove` deletes the whole slot:** `del self.collection[hashed_key]` also removes every other key that shares the hash. Removing `"dog"` would delete `"god"` too. Delete only the specific key from the nested dictionary.

Also worth tightening:

3. **`lookup` can raise `KeyError`:** `self.collection[hashed_key][key]` fails if the hash exists but the key doesn't (for example, looking up `"odg"`, which has the same hash as `"dog"`). Use `.get(key)` instead.

## Corrected solution

```python
class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, string):
        return sum(ord(char) for char in string)

    def add(self, key, value):
        hashed_key = self.hash(key)
        if hashed_key not in self.collection:
            self.collection[hashed_key] = {}
        self.collection[hashed_key][key] = value

    def remove(self, key):
        hashed_key = self.hash(key)
        if hashed_key in self.collection and key in self.collection[hashed_key]:
            del self.collection[hashed_key][key]

    def lookup(self, key):
        hashed_key = self.hash(key)
        if hashed_key in self.collection:
            return self.collection[hashed_key].get(key)
        return None
```

## Test it

```python
ht = HashTable()

print(ht.hash("dog"))        # 314

ht.add("dog", "Rex")
ht.add("god", "Zeus")        # collision with "dog"
ht.add("cat", "Tom")

print(ht.collection)
# {314: {'dog': 'Rex', 'god': 'Zeus'}, 312: {'cat': 'Tom'}}

print(ht.lookup("dog"))      # Rex
print(ht.lookup("god"))      # Zeus
print(ht.lookup("odg"))      # None (same hash, but never added)

ht.remove("dog")
print(ht.lookup("dog"))      # None
print(ht.lookup("god"))      # Zeus (still there)
```

The last two lines are the key check: removing `"dog"` must leave `"god"` untouched.

## Why this matters

Hash tables power dictionaries, sets, caches, and database indexes. Collision handling is the central problem they solve, and it is a common interview topic. Real hash functions are far more sophisticated than "add up the letters", but the store/lookup structure is the same.
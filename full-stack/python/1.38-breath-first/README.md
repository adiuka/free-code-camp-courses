# Generate Parentheses

Returns every balanced combination of a given number of parenthesis pairs. Returns an error message if `pairs` is not an integer or is less than 1.

## Code

```python
def gen_parentheses(pairs):
    if not isinstance(pairs, int):
        return 'The number of pairs should be an integer'
    if pairs < 1:
        return 'The number of pairs should be at least 1'
    
    queue = [('', 0, 0)]
    result = []
    while queue:
        current, opens_used, closes_used = queue.pop(0)
        if len(current) == 2 * pairs:
            result.append(current)
        else:
            if opens_used < pairs:
                queue.append((current + '(', opens_used + 1, closes_used))
            if closes_used < opens_used:
                queue.append((current + ')', opens_used, closes_used + 1))
    
    return result

print(gen_parentheses(2))
print(gen_parentheses(3))
```

## How it works

The function does a breadth-first search over partial strings. Each queue entry holds the string and the number of `(` and `)` used.

- Add `(` while fewer than `pairs` have been used.
- Add `)` only when there is an unmatched `(`.
- Save the string once its length reaches `2 * pairs`.

## Output

```
['(())', '()()']
['((()))', '(()())', '(())()', '()(())', '()()()']
```

## Note

`queue.pop(0)` takes O(n) time. For larger inputs, use `collections.deque` and `popleft()`.
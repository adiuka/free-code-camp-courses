# Singly Linked List in Python

A minimal singly linked list with `add`, `remove`, and `is_empty`.

## Structure

- **`Node`**: holds an `element` and a `next` pointer (`None` at the end).
- **`LinkedList`**: tracks the `head` node and the `length`.

## Methods

| Method | What it does | Time |
|---|---|---|
| `is_empty()` | Returns `True` if `length == 0` | O(1) |
| `add(element)` | Appends a node at the end of the list | O(n) |
| `remove(element)` | Removes the first node matching `element`; does nothing if not found | O(n) |

## How it works

- **`add`**: if the list is empty, the new node becomes the `head`. Otherwise, walk to the last node and link the new node to it. Increment `length` either way.
- **`remove`**: walk the list while tracking `previous_node` and `current_node`.
  - Not found (`current_node is None`): return without changes.
  - Found in the middle or end: set `previous_node.next = current_node.next`.
  - Found at the head: set `self.head = current_node.next`.
  - Decrement `length` only when a node was actually removed.

## Code

```python
class LinkedList:
    class Node:
        def __init__(self, element):
            self.element = element
            self.next = None

    def __init__(self):
        self.length = 0
        self.head = None

    def is_empty(self):
        return self.length == 0

    def add(self, element):
        node = self.Node(element)
        if self.is_empty():
            self.head = node
        else:
            current_node = self.head
            while current_node.next is not None:
                current_node = current_node.next
            current_node.next = node
        self.length += 1

    def remove(self, element):
        previous_node = None
        current_node = self.head
        while current_node is not None and current_node.element != element:
            previous_node = current_node
            current_node = current_node.next
        if current_node is None:
            return
        elif previous_node is not None:
            previous_node.next = current_node.next
        else:
            self.head = current_node.next
        self.length -= 1
```

## Example

```python
my_list = LinkedList()
print(my_list.is_empty())  # True

my_list.add(1)
my_list.add(2)
print(my_list.is_empty())  # False
print(my_list.length)      # 2

my_list.remove(1)
print(my_list.length)      # 1
```
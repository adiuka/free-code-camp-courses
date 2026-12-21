# Tower of Hanoi

Move all disks from the first rod to the last rod, one disk at a time, never placing a larger disk on a smaller one.

## Numbering

- Disks are numbered by size: `1` is the smallest, `n` is the largest.
- Each rod is a list read bottom to top, so the **last item is the top disk**.
- Rods are `rods[0]`, `rods[1]`, `rods[2]`. The start is `[[3, 2, 1], [], []]` for 3 disks.
- The puzzle takes `2**n - 1` moves (7 for 3 disks).

## Solution

```python
def hanoi_solver(n):
    rods = [list(range(n, 0, -1)), [], []]

    def snapshot():
        return ' '.join(str(rod) for rod in rods)

    states = [snapshot()]  # starting arrangement

    def move(disks, source, target, spare):
        # Goal: move a tower of `disks` disks from source to target,
        # using spare as temporary parking.
        if disks == 0:
            return  # nothing to move, stop

        # Step 1: move the smaller tower (disks - 1) onto the spare rod
        move(disks - 1, source, spare, target)

        # Step 2: move the bottom disk to the target.
        # This is the only line where a disk actually moves.
        rods[target].append(rods[source].pop())
        states.append(snapshot())

        # Step 3: move the smaller tower from the spare rod onto the target
        move(disks - 1, spare, target, source)

    move(n, 0, 2, 1)
    return '\n'.join(states)
```

## The Idea

To move a tower of N disks from A to C using B:

1. Move the top N-1 disks from A to B.
2. Move the one remaining disk from A to C.
3. Move those N-1 disks from B to C.

Steps 1 and 3 are the same problem with a smaller tower, so the function calls itself. With 0 disks there is nothing to do, which stops the calls.

## Key Points

- **A disk moves with one line:** `rods[target].append(rods[source].pop())` takes the top disk off one rod and puts it on another.
- **The rules are never checked.** The order of the moves guarantees them: the smaller disks are always parked on the spare rod before the bigger disk moves.
- **The moves are not hard-coded.** Only the three-step recipe is fixed, and the sequence of moves is generated when the function runs.
- **The rod roles swap between calls.** In step 1 the spare rod is the destination, and in step 3 it is the starting point.
- **Output format:** each snapshot joins the three rods with a space, and snapshots are joined with newlines.
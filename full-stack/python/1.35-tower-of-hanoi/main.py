def hanoi_solver(n):
    rods = [[n for n in range(n, 0, -1)], [], []]

    def snapshot():
        return ' '.join(str(rod) for rod in rods)

    states = [snapshot()]

    def move(disks, source, target, spare):
        if disks == 0:
            return
        move(disks - 1, source, spare, target)
        rods[target].append(rods[source].pop())
        states.append(snapshot())
        move(disks - 1, spare, target, source)

    move(n, 0, 2, 1)
    return '\n'.join(states)

print(hanoi_solver(3))
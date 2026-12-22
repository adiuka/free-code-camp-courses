def solve_n_queens(n):
    result = []
    if n < 1:
        return result

    sollutions = []

    def is_safe(placement, col):
        row = len(placement)
        for r, c in enumerate(placement):
            if c == col or row - r == abs(col - c):
                return False
        return True

    def place(placement):
        if len(placement) == n:
            sollutions.append(placement.copy())
            return

        for col in range(n):
            if is_safe(placement, col):
                placement.append(col)
                place(placement)
                placement.pop()

    place([])
    return sollutions


print(solve_n_queens(6))

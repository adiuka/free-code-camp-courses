def fibonacci(n):
    sequence = [0, 1]
    
    for i in range(2, n + 1):
        sequence.append(sequence[i - 2] + sequence[i - 1])

    return sequence[n]

print(fibonacci(3))
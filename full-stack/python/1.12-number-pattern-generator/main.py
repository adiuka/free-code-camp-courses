def number_pattern(n):
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    
    if n < 1:
        return 'Argument must be an integer greater than 0.'

    numbers = []
    for num in range(1, n + 1):
        numbers.append(str(num))

    return ' '.join(numbers)
    # return " ".join([str(num) for num in range(0, n)])

print(number_pattern(5))
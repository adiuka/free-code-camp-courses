def range_of_numbers(start_num, end_num):
    if start_num > end_num:
        return []

    number_range = range_of_numbers(start_num, end_num - 1)
    number_range.append(end_num)
    return number_range

print(range_of_numbers(2, 5))
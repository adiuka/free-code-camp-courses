def verify_card_number(card_number):
    cleaned = ''.join(ch for ch in card_number if ch.isdigit())

    cleaned_array = [int(n) for n in cleaned][::-1]
    for i in range(1, len(cleaned_array), 2):
        doubled_digit = cleaned_array[i] * 2
        if doubled_digit >= 10:
            cleaned_array[i] = sum([int(n) for n in str(doubled_digit)])
        else:
            cleaned_array[i] = doubled_digit
    if sum(cleaned_array) % 10 == 0:
        return 'VALID!'
    else:
        return 'INVALID!'

print(verify_card_number('4111-1111-1111-1111'))
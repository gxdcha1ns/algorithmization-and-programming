def digital_root(n):
    n = abs(n)

    if n < 10:
        return n

    digit_sum = sum(int(digit) for digit in str(n))
    return digital_root(digit_sum)


number = 9875
print(f"Цифровий корінь: {digital_root(number)}")
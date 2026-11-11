def fast_power(base, exponent):
    if not isinstance(exponent, int):
        raise ValueError("Показник степеня має бути цілим числом")

    if exponent == 0:
        return 1

    if exponent < 0:
        return 1 / fast_power(base, -exponent)

    half = fast_power(base, exponent // 2)
    result = half * half

    if exponent % 2:
        result *= base

    return result


base = 2
exponent = 10
print(f"{base}^{exponent} = {fast_power(base, exponent)}")

def generate_parentheses(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Кількість пар має бути цілим невід'ємним числом")

    result = []
    current = []

    def backtrack(opened, closed):
        if len(current) == 2 * n:
            result.append("".join(current))
            return

        if opened < n:
            current.append("(")
            backtrack(opened + 1, closed)
            current.pop()

        if closed < opened:
            current.append(")")
            backtrack(opened, closed + 1)
            current.pop()

    backtrack(0, 0)
    return result


n = 3

for sequence in generate_parentheses(n):
    print(sequence)
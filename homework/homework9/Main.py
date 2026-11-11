def calculate_discount(price, discount_percent):
    if price < 0:
        raise ValueError("Ціна не може бути від'ємною")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Відсоток знижки має бути від 0 до 100")

    return price * (1 - discount_percent / 100)


assert calculate_discount(200.0, 15.0) == 170.0
assert calculate_discount(100.0, 0) == 100.0
assert calculate_discount(100.0, 100) == 0.0
assert calculate_discount(0, 50) == 0.0
assert calculate_discount(150.0, 20) == 120.0

for price, discount_percent in [(-1, 10), (100, -1), (100, 101)]:
    try:
        calculate_discount(price, discount_percent)
    except ValueError:
        pass
    else:
        assert False, "Очікувався ValueError"

print(f"{calculate_discount(200.0, 15.0)} (автотести пройшли успішно)")
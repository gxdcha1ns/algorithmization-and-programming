def validate_grades(grades):
    if not grades:
        raise ValueError("Список оцінок не може бути порожнім")
    if any(not 0 <= grade <= 100 for grade in grades):
        raise ValueError("Оцінки мають бути від 0 до 100")


def calculate_average(grades):
    return sum(grades) / len(grades)


def count_passed(grades, passing_grade=60):
    return sum(grade >= passing_grade for grade in grades)


def analyze_grades(grades, passing_grade=60):
    validate_grades(grades)

    if not 0 <= passing_grade <= 100:
        raise ValueError("Прохідний бал має бути від 0 до 100")

    passed = count_passed(grades, passing_grade)

    return {
        "average": calculate_average(grades),
        "minimum": min(grades),
        "maximum": max(grades),
        "passed": passed,
        "failed": len(grades) - passed
    }


assert calculate_average([80, 100]) == 90
assert count_passed([40, 60, 90]) == 2
assert count_passed([40, 60, 90], passing_grade=70) == 1
assert analyze_grades([50, 60, 100]) == {
    "average": 70.0,
    "minimum": 50,
    "maximum": 100,
    "passed": 2,
    "failed": 1
}

for invalid_grades in ([], [-1, 80], [70, 101]):
    try:
        analyze_grades(invalid_grades)
    except ValueError:
        pass
    else:
        assert False, "Очікувався ValueError"

grades = [85, 92, 58, 74, 100, 49]
report = analyze_grades(grades)

print(f"Середній бал: {report['average']:.2f}")
print(f"Мінімальна оцінка: {report['minimum']}")
print(f"Максимальна оцінка: {report['maximum']}")
print(f"Склали: {report['passed']}")
print(f"Не склали: {report['failed']}")
print("Автотести пройшли успішно")

from math import isfinite


def convert_currency(amount, rate):
    if not isfinite(amount) or amount < 0:
        raise ValueError("Сума має бути скінченною та невід'ємною")
    if not isfinite(rate) or rate <= 0:
        raise ValueError("Курс має бути скінченним та додатним")

    return round(amount * rate, 2)


assert convert_currency(100, 40) == 4000
assert convert_currency(0, 40) == 0
assert convert_currency(10, 1.25) == 12.5

for amount, rate in [(-1, 40), (100, 0), (100, -2), (float("nan"), 40)]:
    try:
        convert_currency(amount, rate)
    except ValueError:
        pass
    else:
        assert False, "Очікувався ValueError"

amount = 100
rate = 40
print(f"Результат конвертації: {convert_currency(amount, rate):.2f}")
print("Автотести пройшли успішно")
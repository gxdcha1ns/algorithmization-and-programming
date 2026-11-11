def moving_averages(prices, k):
    if not isinstance(k, int) or not 1 <= k <= len(prices):
        raise ValueError("Розмір вікна має бути від 1 до довжини списку")

    window_sum = sum(prices[:k])
    averages = [window_sum / k]

    for i in range(k, len(prices)):
        window_sum += prices[i] - prices[i - k]
        averages.append(window_sum / k)

    return averages


prices = [100, 102, 101, 105, 107, 106, 110]
k = 3
averages = moving_averages(prices, k)

for day, average in enumerate(averages, start=1):
    print(f"Дні {day}–{day + k - 1}: середня ціна {average:.2f}")

best = averages.index(max(averages))
print(f"Найбільша середня ціна: {averages[best]:.2f}, дні {best + 1}–{best + k}")

def build_prefix_sums(consumption):
    prefix = [0]

    for value in consumption:
        prefix.append(prefix[-1] + value)

    return prefix


def get_consumption(prefix, first_day, last_day):
    if not 1 <= first_day <= last_day < len(prefix):
        raise ValueError("Некоректний діапазон днів")

    return prefix[last_day] - prefix[first_day - 1]


consumption = [12, 15, 11, 14, 18, 13, 16]
queries = [(1, 3), (2, 5), (1, 7)]
limit = 60
prefix = build_prefix_sums(consumption)

for first_day, last_day in queries:
    total = get_consumption(prefix, first_day, last_day)
    status = "ліміт перевищено" if total > limit else "у межах ліміту"
    print(f"Дні {first_day}–{last_day}: {total} кВт·год, {status}")
import time


def measure_search(collection, target, repeats):
    start = time.perf_counter()

    for _ in range(repeats):
        found = target in collection

    return (time.perf_counter() - start) / repeats


for n in [1_000, 10_000, 100_000, 500_000]:
    numbers_list = list(range(n))
    numbers_set = set(numbers_list)
    target = n - 1

    list_time = measure_search(numbers_list, target, repeats=100)
    set_time = measure_search(numbers_set, target, repeats=100_000)

    print(f"N = {n}")
    print(f"List, середній час пошуку: {list_time:.9f} сек")
    print(f"Set, середній час пошуку: {set_time:.9f} сек")
    print()

import time


def intersection_slow(first, second):
    result = []

    for value in first:
        if value in second and value not in result:
            result.append(value)

    return result


def intersection_fast(first, second):
    remaining = set(second)
    result = []

    for value in first:
        if value in remaining:
            result.append(value)
            remaining.remove(value)

    return result


def measure_time(function, first, second):
    start = time.perf_counter()
    result = function(first, second)
    elapsed = time.perf_counter() - start
    return result, elapsed


assert intersection_slow([1, 2, 2, 4], [2, 4, 4, 5]) == [2, 4]
assert intersection_fast([1, 2, 2, 4], [2, 4, 4, 5]) == [2, 4]

for n in [1_000, 2_000, 5_000]:
    first = list(range(n))
    second = list(range(n // 2, n + n // 2))

    slow_result, slow_time = measure_time(intersection_slow, first, second)
    fast_result, fast_time = measure_time(intersection_fast, first, second)

    assert slow_result == fast_result

    print(f"N = {len(first)}, M = {len(second)}")
    print(f"O(N * M): {slow_time:.6f} сек")
    print(f"O(N + M): {fast_time:.6f} сек")
    print(f"Спільних елементів: {len(fast_result)}")
    print()
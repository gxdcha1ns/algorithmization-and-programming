def lower_bound(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        middle = left + (right - left) // 2
        if arr[middle] < target:
            left = middle + 1
        else:
            right = middle

    return left


def upper_bound(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        middle = left + (right - left) // 2
        if arr[middle] <= target:
            left = middle + 1
        else:
            right = middle

    return left


def count_occurrences(arr, target):
    return upper_bound(arr, target) - lower_bound(arr, target)


if __name__ == "__main__":
    arr = [1, 2, 4, 4, 4, 5, 6, 8, 9]
    target = 4
    print("Кількість входжень:", count_occurrences(arr, target))

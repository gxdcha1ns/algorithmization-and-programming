def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        middle = left + (right - left) // 2

        if arr[middle] == target:
            return middle
        if arr[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


def count_occurrences(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        middle = left + (right - left) // 2
        if arr[middle] < target:
            left = middle + 1
        else:
            right = middle

    first = left
    left = 0
    right = len(arr)

    while left < right:
        middle = left + (right - left) // 2
        if arr[middle] <= target:
            left = middle + 1
        else:
            right = middle

    return left - first


if __name__ == "__main__":
    numbers = [1, 2, 4, 5, 6, 8, 9]
    target = 5
    print("Індекс числа:", binary_search(numbers, target))

    numbers = [1, 2, 4, 4, 4, 5, 6, 8, 9]
    target = 4
    print("ількість входжень:", count_occurrences(numbers, target))

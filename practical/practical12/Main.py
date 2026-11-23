def bubble_sort(arr):
    a = arr.copy()

    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]

    return a


def counting_sort(arr):
    if not arr:
        return []

    k = max(arr)
    count = [0] * (k + 1)

    for num in arr:
        count[num] += 1

    result = []

    for i in range(len(count)):
        for j in range(count[i]):
            result.append(i)

    return result


numbers = [7, 3, 9, 1, 5, 2, 8, 4, 6, 3]

print("Початковий масив:", numbers)
print("Bubble Sort:", bubble_sort(numbers))
print("Counting Sort:", counting_sort(numbers))

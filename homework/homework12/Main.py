def counting_sort(arr):
    if len(arr) == 0:
        return []

    k = max(arr)
    count = [0] * (k + 1)

    for num in arr:
        count[num] += 1

    sorted_arr = []

    for i in range(len(count)):
        while count[i] > 0:
            sorted_arr.append(i)
            count[i] -= 1

    return sorted_arr


data = [4, 2, 2, 8, 3, 3, 1, 0, 4, 0]

print("Відсортований масив:", counting_sort(data))

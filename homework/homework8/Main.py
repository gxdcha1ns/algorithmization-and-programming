def kadane(arr):
    if not arr:
        raise ValueError("Список не може бути порожнім")

    current_sum = max_sum = arr[0]
    current_start = best_start = best_end = 0

    for i in range(1, len(arr)):
        if current_sum < 0:
            current_sum = arr[i]
            current_start = i
        else:
            current_sum += arr[i]

        if current_sum > max_sum:
            max_sum = current_sum
            best_start = current_start
            best_end = i

    return max_sum, arr[best_start:best_end + 1]


arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
max_sum, subarray = kadane(arr)
print(f"Максимальна сума підмасиву {subarray}: {max_sum}")
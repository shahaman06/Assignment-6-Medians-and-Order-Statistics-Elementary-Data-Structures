
import random

def partition(arr, low, high):
    pivot = arr[high]
    i = low
    for j in range(low, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[high] = arr[high], arr[i]
    return i

def randomized_partition(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    return partition(arr, low, high)

def quickselect(arr, low, high, k):
    if low <= high:
        pivot_index = randomized_partition(arr, low, high)

        if pivot_index == k:
            return arr[pivot_index]
        elif pivot_index > k:
            return quickselect(arr, low, pivot_index - 1, k)
        else:
            return quickselect(arr, pivot_index + 1, high, k)

def randomized_select(arr, k):
    return quickselect(arr, 0, len(arr) - 1, k - 1)

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def median_of_medians(arr, k):
    if len(arr) <= 5:
        insertion_sort(arr)
        return arr[k]

    groups = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = []

    for group in groups:
        insertion_sort(group)
        medians.append(group[len(group)//2])

    pivot = median_of_medians(medians, len(medians)//2)

    lows = [x for x in arr if x < pivot]
    highs = [x for x in arr if x > pivot]
    pivots = [x for x in arr if x == pivot]

    if k < len(lows):
        return median_of_medians(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return median_of_medians(highs, k - len(lows) - len(pivots))

def deterministic_select(arr, k):
    return median_of_medians(arr, k - 1)


if __name__ == "__main__":
    arr = [7, 2, 10, 4, 3]
    k = 3

    print("Array:", arr)
    print("Randomized Select:", randomized_select(arr.copy(), k))
    print("Deterministic Select:", deterministic_select(arr.copy(), k))

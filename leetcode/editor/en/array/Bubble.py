def bubble_sort(arr, low, high):
    for i in range(low, high):
        for j in range(low, high - i - 1):
            if arr[j] > arr[j + 1]:
                (arr[j], arr[j + 1]) = (arr[j + 1], arr[j])
    return arr


def bubble_sort_fast_return(arr, low, high):
    for i in range(low, high):
        is_sorted = True
        for j in range(low, high - i - 1):
            if arr[j] > arr[j + 1]:
                (arr[j], arr[j + 1]) = (arr[j + 1], arr[j],)
                is_sorted = False
        if is_sorted:
            print(f"sort completed i:{i}")
            break
    return arr


def bubble(arr):
    return bubble_sort(arr, 0, len(arr))


def buble_fast_return(arr):
    return bubble_sort_fast_return(arr, 0, len(arr))


print(bubble([3, 6, 3, 4, 1, 6, 4]))
print(buble_fast_return([3, 6, 3, 4, 1, 6, 4]))

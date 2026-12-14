def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = []
    middle = []
    right = []

    for i in arr:
        if i < pivot:
            left.append(i)
        elif i == pivot:
            middle.append(i)
        else:
            right.append(i)

    return quick_sort(left) + middle + quick_sort(right)


arr = list(map(int, input("Enter numbers: ").split()))

print("Sorted list:", quick_sort(arr))

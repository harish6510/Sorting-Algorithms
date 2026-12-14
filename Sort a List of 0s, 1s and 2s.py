arr = list(map(int, input("Enter only 0s, 1s and 2s: ").split()))

if any(i not in (0, 1, 2) for i in arr):
    print("Invalid input")
else:
    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1

        elif arr[mid] == 1:
            mid += 1

        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1

    print("Sorted list:", arr)

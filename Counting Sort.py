arr = list(map(int, input("Enter numbers: ").split()))

if arr:
    minimum = min(arr)
    maximum = max(arr)

    count = [0] * (maximum - minimum + 1)

    for i in arr:
        count[i - minimum] += 1

    result = []

    for i in range(len(count)):
        for j in range(count[i]):
            result.append(i + minimum)

    print("Sorted list:", result)
else:
    print("Sorted list: []")

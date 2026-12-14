arr = list(map(int, input("Enter positive numbers or zero: ").split()))

if any(i < 0 for i in arr):
    print("Negative numbers are not supported")

elif arr:
    maximum = max(arr)
    exp = 1

    while maximum // exp > 0:
        buckets = [[] for i in range(10)]

        for num in arr:
            digit = (num // exp) % 10
            buckets[digit].append(num)

        arr = []

        for bucket in buckets:
            arr.extend(bucket)

        exp *= 10

    print("Sorted list:", arr)
else:
    print("Sorted list: []")

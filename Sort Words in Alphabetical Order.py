s = input("Enter words: ")
words = s.split()

for i in range(len(words)):
    for j in range(len(words) - i - 1):
        if words[j] > words[j + 1]:
            words[j], words[j + 1] = words[j + 1], words[j]

print("Sorted words:", words)

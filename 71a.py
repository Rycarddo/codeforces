n = int(input())

for i in range(n):
    word = input()
    size = len(word)
    if size > 10:
        print(word[0] + str(size - 2) + word[-1])
    else:
        print(word)

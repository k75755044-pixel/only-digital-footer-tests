numbers_1 = set(map(int, input().split()))
numbers_2 = set(map(int, input().split()))

duplicates = set(numbers_1) & set(numbers_2)

for i in numbers_1:
    for k in numbers_2:
        print(i)

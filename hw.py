numbers_1 = list(map(int, input().split()))
numbers_2 = list(map(int, input().split()))

sum_numbers_1 = 0
sum_numbers_2 = 0

for number in numbers_1:
    sum_numbers_1 += number


for number in numbers_2:
    sum_numbers_2 += number

if sum_numbers_1 > sum_numbers_2:
    print(1)
else:
    print(2)
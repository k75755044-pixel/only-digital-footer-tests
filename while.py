n = int(input())
coins = [25, 10, 5, 1]
count = 0

for i in coins:
    how_many = n // i
    count = count + how_many
    n = n % i

print(count)






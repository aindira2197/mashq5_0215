# 1
n = int(input())
for i in range(n):
    print(i, i ** 2, i ** 3, i ** 4)

# 2
n = int(input())
for i in range(1, n + 1):
    print("*" * (n - i + 1))

# 3
n = int(input())
for i in range(1, n + 1):
    print(" " * (n - i) + "#")

# 4
n = int(input())
s = 0
for i in range(1, n + 1):
    if i % 5 == 0:
        s += i ** 2
print(s)

# 5
n = int(input())
count = 0
for i in range(1, n + 1):
    if i % 2 == 0 and i % 3 == 0:
        count += 1
print(count)

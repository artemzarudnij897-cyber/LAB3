n = int(input())
zeros = 0
for _ in range(n):
    num = int(input())
    if num == 0:
        zeros += 1
print(zeros)
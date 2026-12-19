prev = int(input())
greater_count = 0
if prev != 0:
    while True:
        curr = int(input())
        if curr == 0:
            break
        if curr > prev:
            greater_count += 1
        prev = curr
print(greater_count)
# Topic: Loops

for i in range(3):
    print(i)

n = 3
while n > 0:
    print(n)
    n -= 1

for x in [1, 2, 3, 4]:
    if x == 3:
        break
    if x % 2 == 0:
        continue
    print("odd:", x)

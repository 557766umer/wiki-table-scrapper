#triangle pattern
i = 1
while i <= 5:
    print(" " * (5 - i) + "* " * i)
    i += 1


# square pattern
i = 1
while i <= 5:
    print("* " * 5)
    i += 1

# diamond pattern
n = 5
for i in range(n):
    print(" " * (n - i - 1) + "* " * (i + 1))
for i in range(n - 2, -1, -1):
    print(" " * (n - i - 1) + "* " * (i + 1))

# right triangle pattern
n = 5
i = 0
while i < n:
    print("* " * (i + 1))
    i += 1

# left triangle pattern
n = 5
i = 0
for  i in range (n):
    print(" " * (n - i - 1) + "*" * (i + 1))
    i += 1
# break and continue pattern
n = 5
for i in range(n):
    if i == 2:
        break
    print("*" * (i + 1))
    
y = 5
for j in range(y):
    if j == 2:
        continue
    print("*" * (j + 1))
x = int(input("enter a sequence of numbers:"))
total = 0
for i in range(1, x + 1):
    total += i
print("The sum of numbers from 1 to", x, "is:", total)
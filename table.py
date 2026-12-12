x = input("enter a number:")
y = 1
if x.isdigit():
    x = int(x)
    while y <= 10:
        print(x, "*", y, "=", x * y)
        y +=1
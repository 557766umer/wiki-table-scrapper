num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
operation = input("Enter the operation (+, -, *, /): ")
if num1.isdigit() and num2.isdigit():
    num1 = int(num1)
    num2 = int(num2)
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"
    else:
        result = "Invalid operation or number"
else:
    result = "Invalid operation or number"
    print("Invalid operation or number")

print("The result is: " + str(result))

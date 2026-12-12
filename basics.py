#first script
a = 5
input_value = input("Enter your age:")
age = int(input_value)
b = a + age

print("you will be ", str(b), "in 5 years ")

#second script
x = int(input("enter your number:"))
y = int(input("enter your second number:"))
z = str(x + y)
print("the sum of your numbers is: " + z)

# third script
bill = float(input("Enter the bill amount: "))
tip_percentage = float(input("Enter the tip percentage (as a decimal): "))
bill_divider =int(input("Enter the number of people to split the bill: "))
total_amount = bill + (bill * tip_percentage)
per_person_amount = total_amount / bill_divider

print("The total amount to be paid is: $" + str(total_amount))
print("Each person should pay: $" + str(per_person_amount))


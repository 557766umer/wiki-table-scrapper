user_input = input("Enter your marks: ")

if user_input.isdigit():
    marks = int(user_input)
    
    if marks < 0 or marks > 100:
        grade = "invalid marks"
    elif marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    elif marks >= 60:
        grade = "D"
    elif marks >= 50:
        grade = "E"
    else:
        grade = "F"
else:
    grade = "invalid marks"

print("Your grade is: " + grade)

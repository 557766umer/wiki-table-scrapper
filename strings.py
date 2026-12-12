#with loop
x = input("enter your word: ").strip().replace(" ","")
i = 0
for i in range(len(x)):
    i += 1
print("The length of the word is:", i)

#with string function
y = input("enter your word: ").strip().replace(" ","")
print(f"your word is: {len(y)} characters long")

# plaindrome check
z = input("enter your word: ").strip().lower().replace(" ","")
if z == z[::-1]:
    print("The word is a palindrome")
else:
    print("The word is not a palindrome")
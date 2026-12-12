import random as rd
try:
    b = 10
    while b>-1:
        a = rd.randint(1, 100)
        x = int(input("Guess a number between 1 and 100: "))
        if x == a:
                print("You guessed it right!")
                break 
        else:
                print("guess again!  print space to escape")
                print("you have", b, "attempts left")
                b -= 1

except:
    print("enter a real/positive number")

finally:
    print(f"the actual number was {a}")


# Number guessing game
import random
low = 1
high = 100
isRunning=True
number=random.randint(low, high)
number_of_guesses=0
print("Number guessing game")
while isRunning:
    guess=int(input(f"Enter a number between {low} and {high} : "))
    number_of_guesses+=1
    if guess>high or guess<low:
        print("the number u entered is out of range try again!")
    elif guess<number :
        print("Too low!")
    elif guess>number:
        print("too high!")
    else:
        print(f"Correct the number is {number}")
        print(f"The number you guessed is {guess}")
        print(f"The number of guesses is {number_of_guesses}")
        isRunning=False

    
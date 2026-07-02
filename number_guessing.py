# number guessing

import random

num = random.randint(1,100)
attempt = 0

print("Welcome to number guessing game")
print("I am thinking a number between 1 to 100")

while True:
    guess = int(input("Take a guess: "))
    attempt += 1
    
    if guess < num:
        print("Too low! Try again.")
    elif guess > num:
        print("Too high! Try again.")
    else:
        print(f"🎉 Congratulations! You guessed the number in {attempt} attempts.")
        break
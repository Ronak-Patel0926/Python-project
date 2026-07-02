import random

comp = ("rock", "paper", "scissors")
computer = random.choice(comp)

your = input("Enter your choice :").strip().lower()

print("computer choice :", computer)
print("your choice is :", your)

if computer == your:
    print("Drawwww!!!")
elif computer == 'rock' and your == 'paper':
    print("You won!!")
elif computer == 'rock' and your == 'scissors':
    print("You loss, try again")
elif computer == 'paper' and your == 'rock':
    print("You loss, try again")
elif computer == 'paper' and your == 'scissors':
    print("You won !!")
elif computer == 'scissors' and your == 'rock':
    print("You won !!")
elif computer == 'scissors' and your == 'paper':
    print("You loss, try again")
else:
    print("No match !")
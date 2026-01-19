import random 
import time
choices = ["rock", "paper", "scissors"]

while True:
    print("Enter your choice (rock, paper, scissors) or 'quit' to exit:")

    userinput = input().lower()

    if userinput == "quit":
        print("thanks for playing")
        break

    if userinput not in choices:
        print("invalid choice")
        continue
    comp = random.choice(choices)

    print("the computer is choosing ...")
    time.sleep(2)
    print(f"the computer chose: {comp}")
    if userinput == comp:
        print("it's a tie")
    elif (userinput == "rock" and comp == "scissors") or \
         (userinput == "paper" and comp == "rock") or \
         (userinput == "scissors" and comp == "paper"):
        print("you win!")
    else:
        print("you lose!")  
import random 
import time
pchoices = ["rock", "paper", "scissors", "nigga"]
choices = ["rock", "paper", "scissors"]
wins = 0
loses = 0

while True:
    print("Enter your choice (rock, paper, scissors) or 'quit' to exit:")

    userinput = input().lower()
    if (userinput == "nigga"):
        print("you racist piece of shit")
        break

    if userinput == "quit":
        print(f"thanks for playing! You won {wins} times and lost {loses} times.")
        break

    if userinput not in pchoices:
        print("invalid choice, please try again.")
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
        wins += 1
        print("you win!")
    
    else:
        loses += 1
        print("you lose!")
         
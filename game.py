# rps.py

import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

while True:

    user = input("\nEnter rock, paper, scissors or exit: ").lower()

    if user == "exit":
        break

    computer = random.choice(choices)

    print("Computer:", computer)

    if user == computer:
        print("Tie")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):

        print("You Win")
        user_score += 1

    else:
        print("Computer Wins")
        computer_score += 1

    print("Score -> You:", user_score, "Computer:", computer_score)

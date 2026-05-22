"""
Workflow of Project:
1- Input from user(Rock, Paper, Scissor)
2- Computer will randomly select one of the three options
3- Results will be compared and winner will be declared

Cases:
A. Rock
Rock - Rock = Tie
Rock - Paper = Paper Wins
Rock - Scissor = Rock Wins

B. Paper
Paper - Rock = Paper Wins
Paper - Paper = Tie
Paper - Scissor = Scissor Wins

C. Scissor
Scissor - Rock = Rock Wins
Scissor - Paper = Scissor Wins
Scissor - Scissor = Tie
"""

import random
item_list = ["Rock", "Paper", "Scissor"]

user_choice = input("Enter your choice = Rock, Paper, Scissor= ").strip().capitalize()
comp_choice = random.choice(item_list)

print(f"User choice = {user_choice}, Computer choice = {comp_choice}")

if user_choice == comp_choice:
    print("Both choices are same: Match Tie")

elif user_choice == "Rock":
    if comp_choice == "Paper":
        print("Paper covers Rock: Computer wins")
    else:
        print("Rock smashes Scissor: User wins")

elif user_choice == "Paper":
    if comp_choice == "Scissor":
        print("Scissor cuts Paper: Computer wins")
    else:
        print("Paper covers Rock: User wins")

elif user_choice == "Scissor":
    if comp_choice == "Paper":
        print("Scissor cuts Paper: User wins")
    else:
        print("Rock smashes Scissor: Computer wins")

else:
    print("Invalid choice! Please enter Rock, Paper, or Scissor.")


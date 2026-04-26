import random

choices = ["stone", "paper", "scissor"]

def get_computer_choice():
    return random.choice(choices)

def get_result(user, computer):
    if user == computer:
        return "draw"
    elif (user == "stone" and computer == "scissor") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissor" and computer == "paper"):
        return "win"
    else:
        return "lose"
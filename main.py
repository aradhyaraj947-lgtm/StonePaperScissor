from game.logic import get_computer_choice, get_result
from game.menu import show_menu

user_score = 0
computer_score = 0

def play_game():
    global user_score, computer_score

    while True:
        user_choice = input("\nEnter stone, paper, scissor (or 'back' to menu): ").lower()

        if user_choice == "back":
            break

        if user_choice not in ["stone", "paper", "scissor"]:
            print("Invalid choice! Try again.")
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        result = get_result(user_choice, computer_choice)

        if result == "win":
            print("You win!")
            user_score += 1
        elif result == "lose":
            print("You lose!")
            computer_score += 1
        else:
            print("It's a draw!")

        print(f"Score -> You: {user_score} | Computer: {computer_score}")

def show_rules():
    print("\n===== RULES =====")
    print("Stone beats Scissor")
    print("Paper beats Stone")
    print("Scissor beats Paper")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        play_game()
    elif choice == "2":
        show_rules()
    elif choice == "3":
        print("Exiting Game...")
        break
    else:
        print("Invalid choice!")
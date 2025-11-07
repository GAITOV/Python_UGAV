import random

number = random.randint(1, 100)

options = ["rock", "paper", "scissors"]

while True:
    user_choice = input("Enter rock, paper, or scissors (or 'quit' to exit): ").lower()
    print("--------------------------------------------------------------------------")
    print()
    if user_choice == "quit":
        print("Thanks for playing!")
        break
    if user_choice not in options:
        print("Invalid choice. Please try again.")
        continue
    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")
    print("--------------------------------------------------------------------------")
    print()
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
            (user_choice == "scissors" and computer_choice == "paper"):
            print("You win!")
    else:
        print("Computer wins!")
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break
    print("--------------------------------------------------------------------------")
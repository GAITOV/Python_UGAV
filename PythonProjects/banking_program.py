def show_balance(balance):
    print(f"Your balance is DKK{balance:.2f}: ")

def deposit():
    amount = float(input("How much would you like to deposit?: "))
    if amount < 0:
        input("That is not a valid amount: ")
        return 0
    else:
        return amount
def withdraw(balance):
    amount= float(input("How much would you like to withdraw?: "))
    if amount > balance:
        print("Insufficient funds")
        return 0
    elif amount < 0:
        print("Please enter the amount in positive")
        return 0
    else:
        return amount
    
def main():
    balance = 0
    is_running = True

    while is_running:
        print()
        print("----------------------------------")
        print()
        print("Velkommen til VestJysk Bank")
        print()
        print("----------------------------------")
        print()
        print("What would you like to do?")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print()
        print("----------------------------------")
        print()
        choice = int(input("Which of the above actions (1-4)?: "))
        if choice == 1:
            print()
            print("----------------------------------")
            print()
            show_balance(balance)
            print()
            print("----------------------------------")
            print()
        elif choice ==2:
            print()
            print("----------------------------------")
            print()
            balance += deposit()
            print()
            print("----------------------------------")
            print()
        elif choice == 3:
            print()
            print("----------------------------------")
            print()
            balance -= withdraw(balance)
            print()
            print("----------------------------------")
            print()
        elif choice == 4:
            print()
            print("----------------------------------")
            print()
            print("Have a nice day!")
            break
        else:
            choice = int(input("Please pick one of the above actions (1-4)?: "))
if __name__ == "__main__":
    main()
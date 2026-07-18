def show_balance(balance):
    print("**************************")
    print(f"Your balance is ${balance:.2f}")
    
def deposit(balance):
    print("**************************")
    amount = int(input("Enter the amount to be deposited."))
    print("**************************")
    if amount <  0:
        print("**************************")
        print(f"Amount {amount} is not valid to deposit.")
        print("**************************")
        return 0
    else:
        return amount

def withdraw(balance):
    print("**************************")
    amount = float(input("Enter amount to be withdrawn:"))
    print("**************************")
    if amount > balance:
        print("**************************")
        print(f"Insufficient funds.")
        print("**************************")
        return 0
    elif amount < 0:
        print("**************************")
        print(f"amount must be greater than zero.")
        print("**************************")
        return 0
    else:
        return amount
def main():
    balance = 0
    is_running = True

    while is_running:

        print("**************************")
        print(f"      Banking Program!          ")
        print("**************************")
        print(f"1. Show Balance")
        print(f"2. Depsot")
        print(f"3. Withdraw")
        print(f"4. Exit")
        print("**************************")
        choice = input("Enter your choice (1-4):")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit(balance)
        elif choice == '3':
            balance -= withdraw(balance)

        elif choice == '4':
            is_running = False
        else:
            print("**************************")
            print(f"That choice {choice} is not a valid choice.")
            print("**************************")

    print("Thank you, Have a nice day.")
if __name__ == '__main__':
    main()
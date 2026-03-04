# Simple ATM Program

balance = 5000  # Initial balance

while True:
    # Display ATM menu
    print("\n----- ATM Menu -----")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    # Take user input for choice
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    # Check balance
    if choice == 1:
        print("Your Balance = Rs.", balance)

    # Deposit money
    elif choice == 2:
        try:
            amount = float(input("Enter deposit amount: "))
            if amount > 0:
                balance += amount
                print("Amount deposited successfully.")
            else:
                print("Deposit amount must be positive.")
        except ValueError:
            print("Please enter a valid amount.")

    # Withdraw money
    elif choice == 3:
        try:
            amount = float(input("Enter withdraw amount: "))
            if amount > 0:
                if amount <= balance:
                    balance -= amount
                    print("Please collect your cash.")
                else:
                    print("Insufficient balance.")
            else:
                print("Withdrawal amount must be positive.")
        except ValueError:
            print("Please enter a valid amount.")

    # Exit ATM
    elif choice == 4:
        print("Thank you for using ATM.")
        break

    # Invalid choice
    else:
        print("Invalid choice. Please try again.")
balance = 10000
history = []
while True:
    print("\n--- ATM MENU ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            history.append("Deposited: Rs " + str(amount))
            print("Deposit successful!")
        else:
            print("Enter a valid amount!")
    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            print("Enter a valid amount!")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            history.append("Withdrawn: Rs " + str(amount))
            print("Withdrawal successful!")
    elif choice == "3":
        print("Current Balance: Rs", balance)
    elif choice == "4":
        print("\nTransaction History:")
        for transaction in history:
            print(transaction)
        break
    else:
        print("Invalid choice!")
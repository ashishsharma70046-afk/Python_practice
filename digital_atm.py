balance = 5000

while True:
    print("\n====== DIGITAL ATM ======")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("Your Balance: ₹", balance)

    elif choice == "2":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Money Deposited Successfully!")
        else:
            print("Invalid Amount!")

    elif choice == "3":
        amount = float(input("Enter withdrawal amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance or Invalid Amount!")

    elif choice == "4":
        print("Thank You for Using Digital ATM!")
        break

    else:
        print("Invalid Choice!")
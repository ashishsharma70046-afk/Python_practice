
balance = 10000
pin = 1234

user_pin = int(input("Enter your ATM PIN: "))

if user_pin == pin:

    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Available Balance:", balance)

    elif choice == 2:
        amount = int(input("Enter amount: "))
        if amount > 0:
            balance += amount
            print("Deposit Successful!")
            print("New Balance:", balance)
        else:
            print("Invalid Amount!")

    elif choice == 3:
        amount = int(input("Enter amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal Successful!")
            print("Remaining Balance:", balance)
        else:
            print("Invalid Amount or Insufficient Balance!")

    else:
        print("Invalid Choice!")

else:
    print("Incorrect PIN!")

print("\nThank You for Using ATM!")


balance = 5000

print("===== BANK MANAGEMENT =====")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Your Balance:", balance)

elif choice == 2:
    amount = int(input("Enter deposit amount: "))
    balance += amount
    print("Money Deposited Successfully!")
    print("New Balance:", balance)

elif choice == 3:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful!")
        print("New Balance:", balance)
    else:
        print("Insufficient Balance!")

else:
    print("Invalid Choice!")

print("============================")

expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expenses.append({
            "name": name,
            "amount": amount
        })

        print("Expense Added Successfully!")

    elif choice == "2":
        for expense in expenses:
            print(expense["name"], "-", expense["amount"])

    elif choice == "3":
        total = sum(e["amount"] for e in expenses)
        print("Total Expenses:", total)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
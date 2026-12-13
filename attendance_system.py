
students = {}

while True:
    print("\n===== ATTENDANCE SYSTEM =====")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        if name not in students:
            students[name] = "Not Marked"
            print("Student added successfully!")
        else:
            print("Student already exists!")

    elif choice == "2":
        name = input("Enter student name: ")

        if name in students:
            status = input("Enter P for Present or A for Absent: ").upper()

            if status == "P":
                students[name] = "Present"
                print("Attendance marked!")
            elif status == "A":
                students[name] = "Absent"
                print("Attendance marked!")
            else:
                print("Invalid status!")
        else:
            print("Student not found!")

    elif choice == "3":
        print("\n===== ATTENDANCE REPORT =====")
        for name, status in students.items():
            print(name, ":", status)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

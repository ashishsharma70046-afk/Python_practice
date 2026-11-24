
name = "Ashish"

english = 85
maths = 90
computer = 95

total = english + maths + computer
percentage = total / 3

print("===== STUDENT RESULT =====")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
else:
    print("Grade: C")

print("==========================")

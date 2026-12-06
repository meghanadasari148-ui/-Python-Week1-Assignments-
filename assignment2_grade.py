
print("STUDENT GRADE CALCULATOR")

name = input("Enter student name: ")

n = int(input("Enter number of subjects: "))

total = 0

for i in range(n):
    marks = float(input(f"Enter marks for subject {i+1}: "))

    if marks < 0 or marks > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        exit()

    total += marks

average = total / n

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)

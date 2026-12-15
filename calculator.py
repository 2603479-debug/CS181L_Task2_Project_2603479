
print("Student Marks Calculator")

marks1 = float(input("Enter marks for subject 1: "))
marks2 = float(input("Enter marks for subject 2: "))
marks3 = float(input("Enter marks for subject 3: "))

total = marks1 + marks2 + marks3
percentage = (total / 300) * 100

print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")
if percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)
if min(marks1, marks2, marks3) >= 50:
    print("Result: PASS")
else:
    print("Result: FAIL")
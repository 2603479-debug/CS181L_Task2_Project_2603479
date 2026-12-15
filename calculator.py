
print("Student Marks Calculator")

marks1 = float(input("Enter marks for subject 1: "))
marks2 = float(input("Enter marks for subject 2: "))
marks3 = float(input("Enter marks for subject 3: "))

total = marks1 + marks2 + marks3
percentage = (total / 300) * 100

print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")

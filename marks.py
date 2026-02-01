# Student Marks Analyzer

name = input("Enter student name: ")

marks = []
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

for sub in subjects:
    m = int(input(f"Enter marks for {sub}: "))
    marks.append(m)

total = sum(marks)
average = total / len(marks)

result = "Pass" if all(m >= 35 for m in marks) else "Fail"

print("\n--- Student Report ---")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Result:", result)
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
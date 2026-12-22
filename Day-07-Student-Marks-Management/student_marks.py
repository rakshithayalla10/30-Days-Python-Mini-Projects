# Day 7 - Student Marks Management System
name = input("Enter student name: ")
python = float(input("Enter Python marks: "))
maths = float(input("Enter Maths marks: "))
english = float(input("Enter English marks: "))
ai_ml = float(input("Enter AI & ML marks: "))
computer = float(input("Enter Computer Science marks: "))
total = python + maths + english + ai_ml + computer
average = total / 5
percentage = (total / 500) * 100
print("\n========== STUDENT RESULT ==========")
print("Student Name:", name)
print("Python:", python)
print("Maths:", maths)
print("English:", english)
print("AI & ML:", ai_ml)
print("Computer Science:", computer)
print("------------------------------------")
print("Total Marks:", total, "/ 500")
print("Average:", average)
print("Percentage:", percentage, "%")
if percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 50:
    print("Grade: D")
else:
    print("Grade: F")
if percentage >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")

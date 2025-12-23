import csv
import os
if not os.path.exists("student_records.csv"):
    with open("student_records.csv", "w") as file:
        file.write("Name,Roll Number,Subject 1,Subject 2,Subject 3,Total Marks,Percentage,Grade\n")
student_name = input("Enter your name: ")
student_roll = input("Enter your roll number: ")
s1_marks = float(input("Enter marks for subject 1: "))
s2_marks = float(input("Enter marks for subject 2: "))
s3_marks = float(input("Enter marks for subject 3: "))
total_marks = s1_marks + s2_marks + s3_marks
percentage = (total_marks / 300) * 100
print(f"Student Name: {student_name}")
print(f"Roll Number: {student_roll}")
print(f"Total Marks: {total_marks}/300")
print(f"Percentage: {percentage}%")
if percentage >= 90:
    grade = 'A'
elif percentage >= 80:
    grade = 'B'
elif percentage >= 70:
    grade = 'C'
elif percentage >= 60:
    grade = 'D'
else:
    grade = 'F'
print(f"Grade: {grade}")

file = open("student_records.csv", "a", newline="")
Writer = csv.writer(file)
Writer.writerow([student_name, student_roll, s1_marks, s2_marks, s3_marks, total_marks, percentage, grade])
file.close()
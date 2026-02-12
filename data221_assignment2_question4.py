import pandas as pd

students = pd.read_csv("student.csv")

goodStudents = students[(students.studytime >= 3) & (students.internet <= 1) & (students.absences <= 5)]

goodStudents.to_csv("high_engagement.csv", index = False)

print(f"Students: len{goodStudents}")
print(f"Average grade: {goodStudents.grade.mean()}")
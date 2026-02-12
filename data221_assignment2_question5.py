import pandas as pd

students = pd.read_csv("student.csv")
students["grade_band"] = "Medium"
students.loc[students["grade"] <= 9, "grade_band"] = "Low"
students.loc[students["grade"] >= 15, "grade_band"] = "High"

result = students.groupby("grade_band").agg(students=("grade", "count"),averageAbsences=("absences", "mean"), internetAccessPercentage=("internet", lambda x: x.mean() * 100))
result.to_csv("student_bands.csv")
print(result)
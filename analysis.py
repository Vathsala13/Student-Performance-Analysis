
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("students.csv")

print("\n===== STUDENT PERFORMANCE ANALYSIS =====")

# Display dataset
print("\nStudent Dataset:")
print(data)

# Basic information
print("\nDataset Information:")
print(data.info())

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())

# Average marks
average_score = data["FinalScore"].mean()
print("\nAverage Final Score:", round(average_score, 2))

# Highest score
highest_score = data["FinalScore"].max()
print("Highest Final Score:", highest_score)

# Lowest score
lowest_score = data["FinalScore"].min()
print("Lowest Final Score:", lowest_score)

# Pass percentage (assuming 50 is the pass mark)
passed = (data["FinalScore"] >= 50).sum()
total = len(data)
pass_percentage = (passed / total) * 100

print("Pass Percentage:", round(pass_percentage, 2), "%")

# Relationship between study hours and final scores
correlation = data["StudyHours"].corr(data["FinalScore"])
print("Study Hours and Final Score Correlation:",
      round(correlation, 2))

# Graph 1: Study hours vs final score
plt.figure(figsize=(8, 5))
plt.scatter(data["StudyHours"], data["FinalScore"])
plt.xlabel("Study Hours")
plt.ylabel("Final Score")
plt.title("Study Hours vs Student Performance")
plt.grid(True)
plt.savefig("study_hours_analysis.png")
plt.show()

# Graph 2: Student final scores
plt.figure(figsize=(9, 5))
plt.bar(data["Student"], data["FinalScore"])
plt.xlabel("Students")
plt.ylabel("Final Score")
plt.title("Student Final Score Comparison")
plt.savefig("student_scores.png")
plt.show()

# Graph 3: Attendance vs final score
plt.figure(figsize=(8, 5))
plt.scatter(data["Attendance"], data["FinalScore"])
plt.xlabel("Attendance (%)")
plt.ylabel("Final Score")
plt.title("Attendance vs Student Performance")
plt.grid(True)
plt.savefig("attendance_analysis.png")
plt.show()

print("\nAnalysis completed successfully!")

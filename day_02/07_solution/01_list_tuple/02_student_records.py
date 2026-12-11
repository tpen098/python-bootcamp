student_names = ("Juan", "Maria", "Joseph")
student_scores = (70, 90, 81)

# Print the student scores and names
print("Student Records:")
for name, score in zip(student_names, student_scores):
    print(f"    Student: {name} scored {score} in the exam.")

# Challenge: Print the highest scorer
top_name = student_names[0]
top_score = student_scores[0]
for name, score in zip(student_names, student_scores):
    if score > top_score:
        top_name = name
        top_score = score
print(f"Highest scorer: {top_name} ({top_score})")

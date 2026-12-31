student_records = {
    "Maria": 98,
    "Joseph": 81,
    "Elise": 80,
}
if "Joseph" in student_records:
    print("Already recorded!")
else:
    student_records["Joseph"] = 100
print(student_records["Joseph"])

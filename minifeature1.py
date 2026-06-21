students = []
student = {}
student["name"] = input("Enter Name: ").title()
student["cgpa"] = float(input("Enter CGPA: "))
student["target_role"] = input("Enter Target Role: ").title()
student["student_id"] = (101, "ALG2026")
projects = []
projects.append(input("Project 1: "))
projects.append(input("Project 2: "))
projects.append(input("Project 3: "))
student["projects"] = project
skills = set(input("Enter Skills: ").split())
student["skills"] = skills
if student["cgpa"] >= 7.5:
    student["eligible"] = "Eligible"
else:
    student["eligible"] = "Not Eligible"
students.append(student)
print("\n========== STUDENT REPORT ==========")
for s in students:
    print("Student ID :", s["student_id"])
    print("Name       :", s["name"])
    print("CGPA       :", s["cgpa"])
    print("Target Role:", s["target_role"])
    print("Projects   :", s["projects"])
    print("Skills     :", s["skills"])
    print("Eligibility:", s["eligible"])
    print("-" * 35)
# Day 1 - Practicing Lists and Dictionaries
# Goal: get comfortable with list operations + dictionary key-value access

# ---- Lists ----
subjects = ["Python", "DSA", "Maths", "ML"]

subjects.append("DBMS")               # add new item
subjects.remove("Maths")              # remove an item
print("Subjects:", subjects)
print("Total subjects:", len(subjects))
print("First subject:", subjects[0])
print("Last subject:", subjects[-1])

# looping through a list
print("\nAll subjects I'm studying:")
for subject in subjects:
    print(f"- {subject}")

# ---- Dictionaries ----
student = {
    "name": "Ujjwal",
    "year": 1,
    "branch": "AI/ML",
    "goal": "Google STEP"
}

print("\nStudent Info:")
print(f"Name: {student['name']}")
print(f"Year: {student['year']}")
print(f"Branch: {student['branch']}")
print(f"Goal: {student['goal']}")

# updating a dictionary
student["year"] = 2  # just testing update, not really year 2 yet lol

# looping through a dictionary
print("\nAll details:")
for key, value in student.items():
    print(f"{key} -> {value}")

# ---- Combining both: list of dictionaries ----
tasks = [
    {"task": "Revise lists", "done": True},
    {"task": "Revise dictionaries", "done": True},
    {"task": "Push to GitHub", "done": False}
]

print("\nToday's tasks:")
for t in tasks:
    status = "✅" if t["done"] else "❌"
    print(f"{status} {t['task']}")

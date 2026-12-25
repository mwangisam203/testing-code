"""Topic 26: nested data structures."""


students = [
    {
        "name": "Maya",
        "scores": {"math": 92, "reading": 88},
    },
    {
        "name": "Leo",
        "scores": {"math": 81, "reading": 95},
    },
]

# Nested-data thinking:
# Real data often has layers:
# - a list of students
# - each student is a dictionary
# - each student's scores are another dictionary
for student in students:
    name = student["name"]
    math_score = student["scores"]["math"]
    reading_score = student["scores"]["reading"]
    average = (math_score + reading_score) / 2

    print(f"{name}'s average is {average:.1f}")


# Example 2: find the strongest subject for each student.
# When nested data has named values, loop through `.items()` so you get both
# the subject name and the score together.
for student in students:
    best_subject = None
    best_score = 0

    for subject, score in student["scores"].items():
        if score > best_score:
            best_subject = subject
            best_score = score

    print(f"{student['name']}'s best subject is {best_subject}.")


# Example 3: safely read optional nested data with `.get()`.
# Some real data is incomplete, so `.get()` lets us provide a default instead
# of crashing with a KeyError.
students[0]["contact"] = {"email": "maya@example.com"}

for student in students:
    contact = student.get("contact", {})
    email = contact.get("email", "no email listed")
    print(f"{student['name']} email: {email}")


# Extra example: flatten nested data into simple rows.
# This is useful before saving to CSV or displaying a table.
rows = []
for student in students:
    for subject, score in student["scores"].items():
        rows.append({"name": student["name"], "subject": subject, "score": score})

print(rows)

# How to read nested access:
# student["scores"]["math"]
# means:
# 1. Get the student's scores dictionary.
# 2. From that dictionary, get the math score.
#
# Do not rush nested data. Read one layer at a time.

math_scores = [student["scores"]["math"] for student in students]
print(f"Math scores: {math_scores}")

student_names = [student["name"] for student in students]
print(f"Student names: {student_names}")

phone = students[0].get("contact", {}).get("phone", "not provided")
print(f"First student phone: {phone}")

first_student_name = students[0]["name"]
print(f"First student: {first_student_name}")

average_math = sum(math_scores) / len(math_scores)
print(f"Average math score: {average_math:.1f}")

print(f"Flattened score rows: {len(rows)}")

first_row_subject = rows[0]["subject"]
print(f"First flattened subject: {first_row_subject}")

print(f"Math scores recorded: {len(math_scores)}")

first_math_score = students[0]["scores"]["math"]
print(f"First math score: {first_math_score}")

first_contact = students[0].get("contact", {})
print(f"Contact fields: {list(first_contact)}")

score_row_count = len(rows)
print(f"Flattened score row count: {score_row_count}")

def find_student_score(records, name, subject):
    for record in records:
        if record["name"] == name:
            return record.get("scores", {}).get(subject)
    return None

print(f"Leo math score: {find_student_score(students, 'Leo', 'math')}")

top_math_score = max(record["scores"]["math"] for record in students)
print(f"Top math score: {top_math_score}")

math_by_name = {record["name"]: record["scores"]["math"] for record in students}
print(f"Math scores by name: {math_by_name}")

settings_data = {'display': {'theme': 'dark'}}
theme_name = settings_data.get('display', {}).get('theme', 'light')
print(f'Configured theme: {theme_name}')

class_scores = {'Ari': {'math': 80, 'science': 90}, 'Lee': {'math': 75}}
all_scores = [score for subjects in class_scores.values() for score in subjects.values()]
print(f'Combined nested score count: {len(all_scores)}')

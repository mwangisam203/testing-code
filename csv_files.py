"""Topic 32: reading and writing CSV files."""


import csv


filename = "students.csv"
students = [
    {"name": "Maya", "score": 92},
    {"name": "Leo", "score": 81},
    {"name": "Ari", "score": 95},
]

# CSV thinking:
# CSV is a spreadsheet-friendly text format.
# Each row is one record, and each column has a name.
with open(filename, "w", encoding="utf-8", newline="") as file:
    fieldnames = ["name", "score"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(students)


with open(filename, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    loaded_students = []

    for row in reader:
        # CSV values are read as strings, so convert numbers when needed.
        score = int(row["score"])
        loaded_students.append({"name": row["name"], "score": score})
        print(f"{row['name']} scored {score}")


# Bonus CSV thinking:
# Once CSV rows are loaded into normal dictionaries, you can use the same
# list/dictionary patterns from the rest of the project.
total_score = 0
highest_student = None

for student in loaded_students:
    total_score += student["score"]

    if highest_student is None or student["score"] > highest_student["score"]:
        highest_student = student

average_score = total_score / len(loaded_students)
print(f"Average score: {average_score:.1f}")
print(f"Highest score: {highest_student['name']} with {highest_student['score']}")


# Example 2: filter CSV data after reading it.
# Once rows are converted into dictionaries, filtering works like any list of
# dictionaries in Python.
honor_roll = []
for student in loaded_students:
    if student["score"] >= 90:
        honor_roll.append(student["name"])

print(f"Honor roll: {honor_roll}")


# Example 3: group CSV-style rows into buckets.
# Here we group names by pass/fail status.
students_by_status = {"pass": [], "needs practice": []}

for student in loaded_students:
    if student["score"] >= 70:
        students_by_status["pass"].append(student["name"])
    else:
        students_by_status["needs practice"].append(student["name"])

print(students_by_status)


def average_from_rows(rows):
    # Tip: once CSV data is loaded, write normal helper functions around it.
    total = 0

    for row in rows:
        total += row["score"]

    return total / len(rows)


print(f"Average from helper: {average_from_rows(loaded_students):.1f}")

# CSV habit:
# Use dictionaries when column names matter.
# Convert text values back into numbers before doing math.
# After loading CSV data, ask a real question about it: average, highest,
# lowest, filtered rows, grouped rows, and so on.

sorted_students = sorted(loaded_students, key=lambda student: student["score"])
print(f"Lowest score: {sorted_students[0]['name']}")

highest_score = max(loaded_students, key=lambda student: student["score"])
print(f"Highest score: {highest_score['name']}")

score_range = highest_score["score"] - sorted_students[0]["score"]
print(f"Score range: {score_range}")

print(f"Rounded student average: {average_from_rows(loaded_students):.0f}")

middle_student = sorted_students[len(sorted_students) // 2]
print(f"Middle score: {middle_student['score']}")

print(f"CSV scores analyzed: {len(loaded_students)}")

top_student_name = highest_score["name"]
print(f"Top student name: {top_student_name}")

score_values = [row["score"] for row in loaded_students]
print(f"CSV score values: {score_values}")

highest_score_name = highest_score["name"]
print(f"Highest scoring student: {highest_score_name}")

lowest_score_name = sorted_students[0]["name"]
print(f"Lowest scoring student: {lowest_score_name}")

all_csv_scores = sorted(row["score"] for row in loaded_students)
print(f"Sorted CSV scores: {all_csv_scores}")

def filter_by_minimum_score(rows, minimum):
    return [row for row in rows if row["score"] >= minimum]

high_scorers = filter_by_minimum_score(loaded_students, 90)
print(f"Scores of 90 or more: {[row['name'] for row in high_scorers]}")

def names_at_or_above(rows, cutoff):
    return [row["name"] for row in rows if row["score"] >= cutoff]

print(f"Names scoring 90+: {names_at_or_above(loaded_students, 90)}")

print(f"Students scoring at least 85: {names_at_or_above(loaded_students, 85)}")

from io import StringIO
sample_csv = StringIO('name,score\nAri,88\n')
sample_rows = list(csv.DictReader(sample_csv))
print(f'In-memory CSV row: {sample_rows[0]}')

from io import StringIO
output = StringIO()
writer = csv.DictWriter(output, fieldnames=['name', 'score'])
writer.writeheader()
writer.writerow({'name': 'Lee', 'score': 87})
print(f'CSV text: {output.getvalue().strip()}')

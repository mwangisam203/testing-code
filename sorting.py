"""Topic 17: custom sorting with a key function."""


students = [("Mia", 96), ("Noah", 84), ("Ava", 91)]

# Step 1: Each tuple contains (name, score), so index 1 is the score.
# Step 2: the lambda receives one tuple and returns that score.
# Step 3: sorted uses the returned scores when comparing the tuples.
# Step 4: reverse=True changes the order from lowest-first to highest-first.
# sorted returns a new list, meaning the original `students` list is unchanged.
ranked_students = sorted(students, key=lambda student: student[1], reverse=True)

# Step 5: unpack and print each tuple from the newly ordered list.
for name, score in ranked_students:
    print(f"{name}: {score}")

# Sorting thinking:
# First decide what "best" or "first" means.
# Here, "best" means the highest score, so the key must return the score.


# Tip: `min` and `max` can use the same key idea as `sorted`.
top_student = max(students, key=lambda student: student[1])
print(f"Top student: {top_student[0]}")

lowest_student = min(students, key=lambda student: student[1])
print(f"Needs support: {lowest_student[0]}")

students_by_name = sorted(students, key=lambda student: student[0].lower())
print(f"Students by name: {students_by_name}")

students_low_to_high = sorted(students, key=lambda student: student[1])
print(f"Lowest to highest: {students_low_to_high}")

score_order = sorted(students, key=lambda student: student[1])
print(f"Score order: {score_order}")

names_reverse = sorted((student[0] for student in students), reverse=True)
print(f"Names in reverse order: {names_reverse}")

score_spread = max(score for name, score in students) - min(score for name, score in students)
print(f"Score spread: {score_spread}")

top_two_students = ranked_students[:2]
print(f"Top two students: {top_two_students}")

ranked_names = [name for name, score in ranked_students]
print(f"Ranked names: {ranked_names}")

reverse_student_order = sorted(students, reverse=True)
print(f"Reverse tuple order: {reverse_student_order}")

ascending_names = sorted(name for name, score in students)
print(f"Ascending names: {ascending_names}")

lowest_ranked_student = ranked_students[-1]
print(f"Lowest ranked student: {lowest_ranked_student[0]}")

students_by_score_then_name = sorted(students, key=lambda student: (student[1], student[0].lower()))
print(f"Sorted by score and name: {students_by_score_then_name}")

scores_descending = sorted((score for name, score in students), reverse=True)
print(f"Scores high to low: {scores_descending}")

people = [('Maya', 'Chen'), ('Ari', 'Lopez'), ('Maya', 'Adams')]
people_by_name = sorted(people, key=lambda person: (person[0], person[1]))
print(f'People sorted by name: {people_by_name}')

words_by_length = sorted(['pear', 'fig', 'banana'], key=len, reverse=True)
print(f'Longest words first: {words_by_length}')

"""Topic 3: lists, dictionaries, and loops."""


scores = [82, 95, 71, 88]
student = {"name": "Maya", "scores": scores}

total = 0

# Loop thinking:
# `total` starts at 0 because no scores have been counted yet.
# Each loop adds one more score to the running total.
for score in student["scores"]:
    total += score

average = total / len(student["scores"])
print(f"{student['name']}'s average is {average:.1f}")

# Updating collections:
# Lists are useful when the number of items can grow over time.
student["scores"].append(100)
new_average = sum(student["scores"]) / len(student["scores"])
print(f"After one more test: {new_average:.1f}")

# Dictionaries can also grow by adding a new key.
student["grade"] = "A"
print(f"{student['name']} currently has grade {student['grade']}.")


# Example 2: count how often values appear.
# A dictionary is useful when each key needs its own running total.
colors = ["blue", "red", "blue", "green", "red", "blue"]
color_counts = {}

for color in colors:
    if color not in color_counts:
        color_counts[color] = 0

    color_counts[color] += 1

print(color_counts)


# Example 3: remove items without editing a list while looping over it.
# Build a new list with only the values you want to keep.
raw_tasks = ["study", "", "practice", "", "review"]
clean_tasks = []

for task in raw_tasks:
    if task != "":
        clean_tasks.append(task)

print(clean_tasks)


# Tip: `setdefault` can shorten "create the list if missing, then append".
grouped_words = {}
for word in ["ant", "apple", "bat"]:
    first_letter = word[0]
    grouped_words.setdefault(first_letter, []).append(word)

print(grouped_words)

# A list stores ordered items. A dictionary labels values with keys.
# Use a dictionary when names make the data easier to understand:
# `student["scores"]` is clearer than remembering that scores are item 1.

unique_tasks = set(clean_tasks)
print(f"Unique tasks: {unique_tasks}")

student_name = student.get("name", "Unknown student")
print(f"Student lookup: {student_name}")

sorted_scores = sorted(scores)
print(f"Scores from low to high: {sorted_scores}")

print(f"Highest score so far: {max(scores)}")

print(f"Stored grade: {student['grade']}")

print(f"Lowest score so far: {min(scores)}")

score_total = sum(student["scores"])
print(f"Student score total: {score_total}")

high_score_count = sum(score >= 90 for score in scores)
print(f"Scores of 90 or higher: {high_score_count}")

average_score = sum(scores) / len(scores)
print(f"Average stored score: {average_score:.1f}")

passing_scores_list = [score for score in scores if score >= 70]
print(f"Passing scores: {passing_scores_list}")

last_score = student["scores"][-1]
print(f"Most recent score: {last_score}")

unique_scores = set(scores)
print(f"Unique scores: {unique_scores}")

def average_or_zero(values):
    if not values:
        return 0
    return sum(values) / len(values)

print(f"Empty list average: {average_or_zero([])}")

all_scores_pass = all(score >= 70 for score in scores)
print(f"Did every score pass? {all_scores_pass}")

scores_above_85 = [score for score in scores if score > 85]
print(f"Scores above 85: {scores_above_85}")

number_squares = {number: number ** 2 for number in range(1, 5)}
print(f'Number squares: {number_squares}')

for item_name, item_price in {'book': 8, 'pen': 2}.items():
    print(f'{item_name}: ${item_price}')

stock = {'pens': 12}
paper_count = stock.get('paper', 0)
print(f'Paper in stock: {paper_count}')

queue = ['first', 'second', 'third']
reverse_queue = list(reversed(queue))
print(f'Reversed copy: {reverse_queue}; original: {queue}')

from collections import Counter
letter_counts = Counter('banana')
print(f'Letter frequencies: {letter_counts}')

"""Topic 37: advanced comprehensions."""


scores = [92, 67, 81, 45, 100]

# Comprehension thinking:
# A comprehension can transform values and filter values in one readable line.
# Read this as: "keep each score, but only if the score is passing."
passing_scores = [score for score in scores if score >= 70]
print(f"Passing scores: {passing_scores}")


# You can also choose one value or another with an inline conditional.
# Read this as: "write Pass if the score is high enough, otherwise Fail."
labels = ["Pass" if score >= 70 else "Fail" for score in scores]
print(f"Labels: {labels}")


students = ["maya", "leo", "ari"]

# Dictionary comprehensions build dictionaries.
# Here, each lowercase name becomes a key, and the capitalized name becomes
# the value.
name_lookup = {name: name.title() for name in students}
print(name_lookup)


# Set comprehensions keep only unique results.
first_letters = {name[0] for name in students}
print(first_letters)

# Good taste rule:
# Use comprehensions when they stay readable.
# If the line gets too clever, write a normal loop.

score_labels = {score: ("pass" if score >= 70 else "fail") for score in scores}
print(score_labels)

passing_scores = {score for score in scores if score >= 70}
print(f"Passing scores: {passing_scores}")

name_lengths = {name: len(name) for name in students}
print(f"Name lengths: {name_lengths}")

uppercase_names = [name.upper() for name in students]
print(f"Uppercase names: {uppercase_names}")

uppercase_lookup = {name: name.upper() for name in students}
print(f"Uppercase lookup: {uppercase_lookup}")

lowercase_lookup = {name.lower(): name for name in students}
print(f"Lowercase name lookup: {lowercase_lookup}")

pass_count = list(score_labels.values()).count("pass")
print(f"Passing label count: {pass_count}")

failing_scores = [score for score in scores if score < 70]
print(f"Scores below passing: {failing_scores}")

uppercase_labels = {score: label.upper() for score, label in score_labels.items()}
print(f"Uppercase labels: {uppercase_labels}")

pass_rate = sum(score >= 70 for score in scores) / len(scores)
print(f"Passing rate: {pass_rate:.0%}")

passing_score_total = sum(passing_scores)
print(f"Total of passing scores: {passing_score_total}")

score_summary = {score: "pass" if score >= 70 else "review" for score in scores}
print(f"Score summary: {score_summary}")

review_scores = [score for score in scores if score < 70]
print(f"Scores to review: {review_scores}")

large_scores = {name: score for name, score in {'Ari': 68, 'Maya': 91}.items() if score >= 70}
print(f'Scores at least 70: {large_scores}')

code_names = {'py': 'Python', 'js': 'JavaScript'}
name_codes = {name: code for code, name in code_names.items()}
print(f'Code for Python: {name_codes["Python"]}')

"""Topic 38: lambda functions and sorting decisions."""


tasks = [
    {"title": "study Python", "priority": 2, "minutes": 45},
    {"title": "reply to email", "priority": 3, "minutes": 10},
    {"title": "exercise", "priority": 1, "minutes": 30},
]

# Lambda thinking:
# A lambda is a small unnamed function.
# It is useful when Python needs a tiny rule right now, like a sorting key.
by_priority = sorted(tasks, key=lambda task: task["priority"])

print("Tasks by priority:")
for task in by_priority:
    print(f"- {task['title']}")


# Sorting by more than one value:
# Return a tuple from the key. Python compares the first item, then the second.
by_priority_then_time = sorted(
    tasks,
    key=lambda task: (task["priority"], task["minutes"]),
)

print("Tasks by priority, then time:")
for task in by_priority_then_time:
    print(f"- {task['title']} ({task['minutes']} minutes)")


def task_duration(task):
    # Tip: use a named function instead of lambda when the rule deserves a name.
    return task["minutes"]


shortest_first = sorted(tasks, key=task_duration)
print("Shortest tasks first:")
for task in shortest_first:
    print(f"- {task['title']}")

# Lambda is not better than `def`; it is just shorter.
# If the logic needs comments, use a normal named function.

long_tasks = [task for task in tasks if task["minutes"] >= 30]
print(f"Long tasks: {[task['title'] for task in long_tasks]}")

alphabetical_tasks = sorted(tasks, key=lambda task: task["title"].lower())
print(f"Alphabetical tasks: {[task['title'] for task in alphabetical_tasks]}")

longest_task = max(tasks, key=lambda task: task["minutes"])
print(f"Longest task: {longest_task['title']}")

shortest_task = min(tasks, key=lambda task: task["minutes"])
print(f"Shortest task: {shortest_task['title']}")

largest_task = max(tasks, key=lambda task: task["minutes"])
print(f"Largest task duration: {largest_task['minutes']} minutes")

tasks_by_title_length = sorted(tasks, key=lambda task: len(task["title"]))
print(f"Shortest title: {tasks_by_title_length[0]['title']}")

longest_title_first = sorted(tasks, key=lambda task: len(task["title"]), reverse=True)
print(f"Longest task title: {longest_title_first[0]['title']}")

tasks_by_title = sorted(tasks, key=lambda task: task["title"].lower())
print(f"First title alphabetically: {tasks_by_title[0]['title']}")

task_title_lengths = [len(task["title"]) for task in tasks]
print(f"Task title lengths: {task_title_lengths}")

short_title_first = sorted(tasks, key=lambda task: len(task["title"]))
print(f"Shortest task title: {short_title_first[0]['title']}")

values_by_distance = sorted([-8, 3, -1, 5], key=abs)
print(f'Values nearest zero first: {values_by_distance}')

city_names = ['oslo', 'Berlin', 'amsterdam']
print(f'Cities alphabetically: {sorted(city_names, key=str.casefold)}')

from operator import itemgetter
ranked_pairs = [('Maya', 91), ('Ari', 85)]
print(f'Pairs by score: {sorted(ranked_pairs, key=itemgetter(1))}')

"""Topic 15: getting an index with enumerate."""


tasks = ["Study Python", "Take a break", "Practice"]

# Step 1: Normally, looping over `tasks` gives us only each task string.
# Step 2: enumerate creates pairs such as (1, "Study Python").
# Step 3: start=1 controls the first number; its default would be 0.
for position, task in enumerate(tasks, start=1):
    # Step 4: Python unpacks each pair into `position` and `task`.
    # The loop repeats once for every item in the list.
    print(f"{position}. {task}")

task_numbers = [f"Task {number}: {task}" for number, task in enumerate(tasks, start=1)]
print(task_numbers)

for index, task in enumerate(tasks):
    print(f"Task at index {index}: {task}")

print(f"Number of tasks: {len(tasks)}")

task_positions = {task: index for index, task in enumerate(tasks, start=1)}
print(f"Task positions: {task_positions}")

print(f"First task: {tasks[0]}")

numbered_tasks = list(enumerate(tasks, start=1))
print(f"Numbered task pairs: {numbered_tasks}")

last_task = tasks[-1]
print(f"Last task: {last_task}")

first_task_number, first_task_text = list(enumerate(tasks, start=1))[0]
print(f"First numbered task: {first_task_number}. {first_task_text}")

later_tasks = list(enumerate(tasks, start=10))
print(f"Tasks numbered from ten: {later_tasks}")

first_position, first_task_text = next(enumerate(tasks, start=1))
print(f"First task position: {first_position} for {first_task_text}")

task_lines = [f"{number}. {task}" for number, task in enumerate(tasks, start=1)]
print(f"Task lines: {task_lines}")

task_number_map = {number: task for number, task in enumerate(tasks, start=1)}
print(f"Task number map: {task_number_map}")

for line_number, line in enumerate(['start', 'finish'], start=1):
    print(f'Line {line_number}: {line}')

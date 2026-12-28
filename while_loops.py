"""Topic 20: while loops and control flags."""


energy = 3

# While-loop thinking:
# Use a `while` loop when you do not know the exact number of repeats upfront.
# The loop continues as long as the condition stays True.
while energy > 0:
    print(f"Keep practicing. Energy left: {energy}")

    # This line is important.
    # Without changing `energy`, the condition would stay True forever.
    energy -= 1

print("Take a break.")


password = "python123"
guess = "python123"
is_logged_in = False

# A flag is a boolean variable that remembers whether something happened.
# Here, `is_logged_in` starts False and changes only after a correct password.
if guess == password:
    is_logged_in = True

if is_logged_in:
    print("Welcome back!")

# Common while-loop checklist:
# 1. What condition keeps the loop running?
# 2. What changes inside the loop?
# 3. What stops the loop?

attempts_left = 3
while attempts_left > 0:
    print(f"Attempts left: {attempts_left}")
    attempts_left -= 1

steps_left = 2
while steps_left > 0:
    print(f"Steps left: {steps_left}")
    steps_left -= 1

counted_total = 0
current_number = 1
while current_number <= 3:
    counted_total += current_number
    current_number += 1
print(f"Counted total: {counted_total}")

print(f"Three step total: {sum(range(1, 4))}")

entries = ['note', 'stop', 'ignored']
while entries:
    entry = entries.pop(0)
    if entry == 'stop': break
    print(f'Processed entry: {entry}')

for_sample = [1, 2, 3, 4]
while for_sample:
    current = for_sample.pop(0)
    if current % 2 == 0:
        continue
    print(f'Odd value kept: {current}')

remaining = [2, 4, 6]
while remaining:
    current_value = remaining.pop()
    if current_value < 0:
        break
else:
    print('Loop finished without break.')

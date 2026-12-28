"""Topic 10: unpacking values."""


person = ("Jordan", 24, "Kentucky")

# Unpacking thinking:
# The left side must match the shape of the data on the right side.
# Here, the tuple has 3 values, so we give Python 3 variable names.
name, age, state = person

numbers = [10, 20, 30, 40]

# `*middle` collects everything that is not first or last.
# This is helpful when you care about the edges more than the center.
first, *middle, last = numbers

print(f"{name} is {age} and lives in {state}.")
print(f"First: {first}, middle: {middle}, last: {last}")

# Unpacking assigns several values at once; `*` gathers the extras.
# A common use is swapping values without a temporary variable:
left = "tea"
right = "coffee"
left, right = right, left
print(f"After swap: left={left}, right={right}")

students = [("Maya", 95), ("Leo", 88), ("Ari", 91)]

# Unpacking in a loop:
# Each item is a tuple with two values, so the loop can unpack them directly.
for student_name, score in students:
    print(f"{student_name} scored {score}")

# This is cleaner than writing:
# for student in students:
#     print(student[0], student[1])

defaults = {"theme": "light", "notifications": True}
overrides = {"theme": "dark"}

# Dictionary unpacking:
# `**defaults` copies the key/value pairs into a new dictionary.
# If the same key appears later, the later value wins.
settings = {**defaults, **overrides}
print(settings)


def create_user(name, role="member", active=True):
    print(f"{name} is an active {role}: {active}")


user_data = {"name": "Sam", "role": "admin"}
create_user(**user_data)


nested_person = ("Maya", ("Python", "CSV"))
person_name, (first_skill, second_skill) = nested_person
print(f"{person_name} knows {first_skill} and {second_skill}.")

coordinates = {"lat": 36.84, "lon": -84.85}
lat, lon = coordinates.values()
print(f"Coordinates: {lat}, {lon}")

first_color, second_color = "blue", "green"
first_color, second_color = second_color, first_color
print(f"Swapped colors: {first_color}, {second_color}")

setting_keys = list(settings)
print(f"Setting keys: {setting_keys}")

setting_pairs = list(settings.items())
print(f"Setting pairs: {setting_pairs}")

first_item, *middle_items, last_item = ["pen", "book", "paper", "folder"]
print(f"Outside items: {first_item}, {last_item}")
print(f"Middle items: {middle_items}")

first_name, last_name = ("Maya", "Chen")
print(f"Name parts: {first_name} / {last_name}")

overridden_theme = settings["theme"]
print(f"Selected theme: {overridden_theme}")

active_setting = settings.get("notifications", False)
print(f"Notifications enabled? {active_setting}")

setting_names, setting_values = list(settings.keys()), list(settings.values())
print(f"Setting names: {setting_names}")
print(f"Setting values: {setting_values}")

person_name, *person_skills = ["Maya", "Python", "CSV"]
print(f"Person: {person_name}; skills: {person_skills}")

light_settings = {**settings, "theme": "light"}
print(f"Light settings: {light_settings}")

first_setting, *remaining_settings = list(settings.items())
print(f"First setting: {first_setting}")
print(f"Other settings: {remaining_settings}")

setting_names = tuple(settings.keys())
print(f"Available settings: {setting_names}")

left, right = 'first', 'second'
left, right = right, left
print(f'Swapped values: {left}, {right}')

for position, color in enumerate(['blue', 'gold'], start=1):
    print(f'Color {position}: {color}')

default_options = {'theme': 'light', 'sound': True}
user_options = {'theme': 'dark'}
final_options = {**default_options, **user_options}
print(f'User option overrides default: {final_options}')

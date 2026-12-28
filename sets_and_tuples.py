"""Topic 7: sets and tuples."""


colors = ["blue", "red", "blue", "green"]

# Set thinking:
# If the question is "Have I seen this before?" or "What is unique?",
# a set is usually the right tool.
unique_colors = set(colors)

# Tuple thinking:
# Use a tuple for a small group of values that belong together and should not
# be changed accidentally.
location = (36.84, -84.85)

print(f"Unique colors: {unique_colors}")
print(f"Latitude: {location[0]}")

# Sets remove duplicates. Tuples are ordered and cannot be changed.
print(f"Is red included? {'red' in unique_colors}")

warm_colors = {"red", "orange", "yellow"}
favorite_colors = {"blue", "red", "green"}
print(f"Colors in both sets: {warm_colors & favorite_colors}")

print(f"Is red a warm color? {'red' in warm_colors}")

more_colors = unique_colors | {"purple"}
print(f"Combined colors: {more_colors}")

primary_colors = {"red", "blue", "yellow"}
print(f"Colors not in the original set: {primary_colors - unique_colors}")

print(f"Coordinate pair length: {len(location)}")

print(f"Last unique color alphabetically: {max(unique_colors)}")

new_colors = {"blue", "pink"} - unique_colors
print(f"Colors not already listed: {new_colors}")

print(f"Number of unique colors: {len(unique_colors)}")

print(f"Sorted unique colors: {sorted(unique_colors)}")

green_is_unique = "green" in unique_colors
print(f"Green is in the unique set? {green_is_unique}")

shared_colors = unique_colors & {"blue", "purple"}
print(f"Shared colors: {shared_colors}")

print(f"Are all favorite colors unique? {len(favorite_colors) == len(set(favorite_colors))}")

required_colors = {'red', 'blue'}
chosen_colors = {'red', 'blue', 'green'}
print(f'All required colors chosen? {required_colors <= chosen_colors}')

point_x, point_y = (4, 7)
print(f'Point is at x={point_x}, y={point_y}')

first_group = {'Ari', 'Maya'}
second_group = {'Maya', 'Lee'}
print(f'Names in only one group: {first_group ^ second_group}')

fixed_permissions = frozenset({'read', 'share'})
print(f'Can share? {"share" in fixed_permissions}')

morning_tasks = {'read', 'walk'}
evening_tasks = {'cook', 'review'}
print(f'No shared tasks? {morning_tasks.isdisjoint(evening_tasks)}')

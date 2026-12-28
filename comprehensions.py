"""Topic 8: list comprehensions."""


numbers = [1, 2, 3, 4, 5, 6]

# Comprehension thinking:
# Read from left to right after the first expression:
# "for each number in numbers, if the number is even, keep number squared."
squares_of_even_numbers = [number**2 for number in numbers if number % 2 == 0]

print(squares_of_even_numbers)

# Read it as: square each number, but only when the number is even.
# The same idea as a loop:
# 1. Visit each item.
# 2. Optionally filter items.
# 3. Transform the items you keep.

odd_numbers = [number for number in numbers if number % 2 != 0]
print(f"Odd numbers: {odd_numbers}")

number_text = [str(number) for number in numbers]
print(f"Numbers as text: {number_text}")

doubled_numbers = [number * 2 for number in numbers]
print(f"Doubled numbers: {doubled_numbers}")

next_numbers = [number + 1 for number in numbers]
print(f"Next numbers: {next_numbers}")

reversed_numbers = numbers[::-1]
print(f"Reversed numbers: {reversed_numbers}")

short_numbers = [number for number in numbers if number < 4]
print(f"Numbers under four: {short_numbers}")

even_count = len([number for number in numbers if number % 2 == 0])
print(f"Even number count: {even_count}")

large_numbers = [number for number in numbers if number >= 5]
print(f"Numbers at least five: {large_numbers}")

cubes = [number ** 3 for number in numbers]
print(f"Number cubes: {cubes}")

number_strings = [str(number) for number in numbers]
print(f"Number strings: {number_strings}")

half_numbers = [number / 2 for number in numbers]
print(f"Half values: {half_numbers}")

multiples_of_three = [number for number in numbers if number % 3 == 0]
print(f"Multiples of three: {multiples_of_three}")

positive_values = [number for number in numbers if number > 0]
print(f"Positive values: {positive_values}")

labels = ['even' if number % 2 == 0 else 'odd' for number in range(1, 5)]
print(f'Number labels: {labels}')

coordinate_pairs = [(x, y) for x in range(2) for y in range(2)]
print(f'Coordinate pairs: {coordinate_pairs}')

rows_of_numbers = [[1, 2], [3, 4]]
flat_numbers = [number for row in rows_of_numbers for number in row]
print(f'Flattened numbers: {flat_numbers}')

unique_word_lengths = {len(word) for word in ['sun', 'moon', 'sky']}
print(f'Unique word lengths: {unique_word_lengths}')

number_labels = [f'{index}: {word}' for index, word in enumerate(['one', 'two'], start=1)]
print(f'Numbered words: {number_labels}')

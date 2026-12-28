"""Topic 12: generators and yield."""


def countdown(start):
    # Generator thinking:
    # Use `yield` when you want to produce a sequence gradually.
    # The function pauses after each yield and continues from the same spot
    # during the next loop cycle.
    while start > 0:
        yield start
        start -= 1


for number in countdown(3):
    print(number)


# Tip: generator expressions are compact one-time generators.
even_squares = (number**2 for number in range(6) if number % 2 == 0)
print(list(even_squares))

# `yield` produces one value at a time and pauses the function between values.
# This is useful when a full list would be too large or unnecessary.

countdown_values = list(countdown(2))
print(f"Countdown values: {countdown_values}")

squares = sum(number * number for number in range(1, 5))
print(f"Sum of squares: {squares}")

first_count = next(countdown(1))
print(f"First generated count: {first_count}")

print(f"Countdown total: {sum(countdown(3))}")

print(f"Four step countdown: {list(countdown(4))}")

print(f"Largest countdown value: {max(countdown(4))}")

first_even = next((number for number in range(10) if number % 2 == 0), None)
print(f"First even number: {first_even}")

remaining_counts = list(countdown(2))
print(f"Remaining counts: {remaining_counts}")

first_three_counts = list(countdown(3))
print(f"First three counts: {first_three_counts}")

single_count = tuple(countdown(1))
print(f"Single generated count: {single_count}")

countdown_set = set(countdown(3))
print(f"Countdown values as a set: {countdown_set}")

def count_up(start, stop):
    while start <= stop:
        yield start
        start += 1

print(f"Generated range: {list(count_up(2, 5))}")

def positive_numbers(limit):
    for number in range(1, limit + 1):
        yield number

print(f"Generated positive numbers: {list(positive_numbers(4))}")

print(f"Positive number total: {sum(positive_numbers(5))}")

def squares(limit):
    for number in range(1, limit + 1):
        yield number ** 2
print(f'Generated squares: {list(squares(4))}')

square_total = sum(number * number for number in range(1, 4))
print(f'Sum of first three squares: {square_total}')

def even_values(values):
    for value in values:
        if value % 2 == 0:
            yield value
print(f'Generated even values: {list(even_values(range(1, 7)))}')

def combined_values(first, second):
    yield from first
    yield from second
print(f'Combined generated values: {list(combined_values([1, 2], [3]))}')

from itertools import islice
first_two_squares = list(islice(squares(100), 2))
print(f'First two generated squares: {first_two_squares}')

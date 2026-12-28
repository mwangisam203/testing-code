"""Topic 14: recursion and base cases."""


def factorial(number):
    # Recursion thinking:
    # 1. Find the smallest version of the problem.
    #    1! and 0! are both 1, so we can stop there.
    if number <= 1:
        return 1

    # 2. Shrink the problem toward the base case.
    #    factorial(5) becomes 5 * factorial(4).
    #    factorial(4) becomes 4 * factorial(3), and so on.
    return number * factorial(number - 1)


print(f"5 factorial is {factorial(5)}")


def count_down(number):
    # This smaller recursion example is easier to trace in your head.
    # First print the current number, then call the function with a smaller one.
    if number == 0:
        print("Done")
        return

    print(number)
    count_down(number - 1)


count_down(3)


def recursive_sum(numbers):
    # Recursive list thinking:
    # The smallest list is an empty list. Its sum is 0.
    if len(numbers) == 0:
        return 0

    # Split the problem into:
    # - the first number
    # - the sum of the rest of the list
    first = numbers[0]
    rest = numbers[1:]
    return first + recursive_sum(rest)


print(f"Recursive sum: {recursive_sum([2, 4, 6])}")

# The base case stops the calls. Without it, recursion never finishes.
# When stuck on recursion, ask:
# - What is the stopping point?
# - How does each call get closer to that point?
# - What value is returned when the calls unwind?
# Recursion is not always the easiest answer. If a normal loop is clearer,
# use the loop. Clarity beats cleverness.
# Recursive list problems often ask: what do I do with the first item, and
# how do I solve the rest?

print(f"Empty recursive sum: {recursive_sum([])}")

print(f"Zero factorial is {factorial(0)}")

def recursive_power(base, exponent):
    if exponent == 0:
        return 1
    return base * recursive_power(base, exponent - 1)

print(f"Two to the fourth: {recursive_power(2, 4)}")

def recursive_length(text):
    if text == '': return 0
    return 1 + recursive_length(text[1:])
print(recursive_length('code'))

def recursive_countdown(number):
    if number <= 0:
        return []
    return [number] + recursive_countdown(number - 1)
print(f'Recursive countdown: {recursive_countdown(4)}')

def digit_sum(number):
    number = abs(number)
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)
print(f'Digit sum: {digit_sum(428)}')

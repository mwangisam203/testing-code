"""Topic 28: type hints for clearer functions."""


def calculate_area(width: float, height: float) -> float:
    # Type-hint thinking:
    # `width: float` tells readers this function expects a number.
    # `-> float` tells readers this function returns a number.
    #
    # Python still runs dynamically, so hints are not magic guards by default.
    # They are documentation that tools and humans can understand.
    return width * height


def greet_user(name: str, excited: bool = False) -> str:
    # Type hints make the function contract easier to see:
    # input: a name and a yes/no option
    # output: a greeting string
    greeting = f"Hello, {name}"

    if excited:
        return greeting + "!"

    return greeting + "."


def average(numbers: list[float]) -> float:
    # Tip: type hints can describe containers too.
    return sum(numbers) / len(numbers)


room_area = calculate_area(12.5, 10)
message = greet_user("Maya", excited=True)

print(f"Room area: {room_area}")
print(message)
print(f"Average: {average([10, 20, 30])}")

# Important habit:
# Type hints answer, "What kind of value should go here?"
# They make bigger code easier to read before you even run it.

def repeat_word(word: str, times: int) -> str:
    return word * times


print(repeat_word("ha", 3))

def format_price(price: float) -> str:
    return f"${price:.2f}"

print(format_price(19.5))

print(f"Small average: {average([2.5, 3.5]):.1f}")

print(f"Formatted small price: {format_price(3.5)}")

print(f"Average score: {average([80, 90, 100]):.1f}")

print(f"Zero price: {format_price(0)}")

print(f"Whole dollar amount: {format_price(100)}")

print(f"Square room area: {calculate_area(5, 5)}")

print(f"Small formatted amount: {format_price(1.2)}")

print(f"Decimal area: {calculate_area(2.5, 4.0)}")

print(f"Average of two values: {average([1.5, 2.5]):.1f}")

def safe_average(numbers: list[float]) -> float | None:
    if not numbers:
        return None
    return sum(numbers) / len(numbers)

print(f"Empty average result: {safe_average([])}")

def format_percent(value: float) -> str:
    return f"{value:.0%}"

print(f"Formatted completion: {format_percent(0.75)}")

width, height = 3.0, 4.0
print(f"Typed rectangle area: {calculate_area(width, height)}")

def find_first_even(values: list[int]) -> int | None:
    for value in values:
        if value % 2 == 0: return value
    return None
print(find_first_even([1, 3, 6, 8]))

def split_name(full_name: str) -> tuple[str, str]:
    first, last = full_name.split(maxsplit=1)
    return first, last
print(f'Name parts: {split_name("Ari Lopez')}')

def count_words(words: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts
print(f'Word counts: {count_words(["go", "stop", "go"])}')

from collections.abc import Sequence
def first_item(values: Sequence[str]) -> str | None:
    return values[0] if values else None
print(f'First sequence item: {first_item(('red', 'blue'))}')

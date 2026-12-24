"""Topic 2: functions, parameters, and return values."""


def calculate_total(price, quantity, discount=0):
    # Function thinking:
    # 1. Put repeatable logic behind a clear name.
    # 2. Use parameters for the values that may change.
    # 3. Return the answer instead of locking the function to one print style.
    subtotal = price * quantity
    discount_amount = subtotal * discount
    final_total = subtotal - discount_amount
    return final_total


def is_passing(score, passing_score=70):
    # Boolean helper thinking:
    # If a question has a yes/no answer, return True or False.
    # The default passing score is 70, but the caller can override it.
    return score >= passing_score


def describe_purchase(price, quantity, discount=0):
    # Example 2: one function can call another function.
    # This keeps the math in `calculate_total` and the message-building here.
    total = calculate_total(price, quantity, discount)
    return f"{quantity} item(s) cost ${total:.2f}"


def create_profile(name, *, role="student", active=True):
    # Example 3: `*` makes later arguments keyword-only.
    # That means calls must say `role="mentor"` instead of relying on position.
    return {"name": name, "role": role, "active": active}


def add_all(*numbers):
    # Tip: `*numbers` gathers any number of positional arguments into a tuple.
    return sum(numbers)


# The arguments are copied into the function's parameters.
total = calculate_total(12.50, 3, discount=0.10)
print(f"Total after discount: ${total:.2f}")
print(f"Score passes? {is_passing(82)}")
print(f"Harder class passes? {is_passing(82, passing_score=85)}")
print(describe_purchase(8, 2, discount=0.25))
print(create_profile("Ari", role="mentor"))
print(f"Add all: {add_all(1, 2, 3, 4)}")

# `return` sends a value back; `print` only displays a value.
# If you can describe a chunk of code with a useful verb phrase,
# it may be a good candidate for a function.
# Tiny functions are not silly when they make the main program easier to read.

def apply_discount(price, *, percent):
    return price * (1 - percent)


print(f"Discounted price: ${apply_discount(100, percent=0.15):.2f}")

def add_tax(price, rate=0.08):
    return price * (1 + rate)

print(f"Price with tax: ${add_tax(25):.2f}")

def greet(name="friend"):
    return f"Hello, {name}!"

print(greet())

print(f"Flexible sum: {add_all(10, 20, 30)}")

print(describe_purchase(5, 3))

print(f"One item total: ${calculate_total(9.99, 1):.2f}")

print(f"Two discounted items: ${calculate_total(4.5, 2, discount=0.1):.2f}")

print(f"Passes an 80 point cutoff? {is_passing(75, passing_score=80)}")

print(f"Passing at the boundary? {is_passing(70)}")

inactive_profile = create_profile("Ari", active=False)
print(f"Profile active? {inactive_profile['active']}")

teacher_profile = create_profile("Riley", role="teacher")
print(f"Teacher role: {teacher_profile['role']}")

print(f"Add two values: {add_all(5, 5)}")

def calculate_tip(subtotal, rate=0.18):
    return subtotal * rate

tip = calculate_tip(40)
print(f"Suggested tip: ${tip:.2f}")

def calculate_subtotal(prices):
    return sum(prices)

print(f"Cart subtotal: ${calculate_subtotal([3.5, 4.0]):.2f}")

print(f"Five item subtotal: ${calculate_subtotal([1, 2, 3, 4, 5]):.2f}")

def clamp(value, minimum, maximum):
    return max(minimum, min(value, maximum))
print(f'Clamped score: {clamp(108, 0, 100)}')

def format_price(amount, *, currency='$', places=2):
    return f'{currency}{amount:.{places}f}'
print(format_price(12.5, currency='EUR '))

def scale(value, factor, /):
    """The slash makes these arguments positional-only."""
    return value * factor
print(f'Scaled value: {scale(6, 3)}')

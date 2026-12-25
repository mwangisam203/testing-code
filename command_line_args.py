"""Topic 33: command-line arguments with sys.argv."""


import sys


# Command-line thinking:
# Sometimes you want to run the same script with different values:
# python3 command_line_args.py Maya
#
# `sys.argv` is the list of words passed to the script.
# Item 0 is always the script name.
if len(sys.argv) >= 2:
    name = sys.argv[1]
else:
    name = "friend"

print(f"Hello, {name}!")


def get_mode(arguments):
    # Small helper functions make command-line parsing easier to test.
    if "--loud" in arguments:
        return "loud"

    return "normal"


mode = get_mode(sys.argv)

if mode == "loud":
    print("PYTHON IS FUN!")
else:
    print("Python is fun.")


if "--repeat" in sys.argv:
    # Tip: command-line flags can turn features on or off.
    print(f"Repeating hello: Hello again, {name}!")

# Bigger projects often use `argparse`, but `sys.argv` is the simple starting
# point for understanding how terminal input reaches your script.

print(f"Argument count: {len(sys.argv)}")

print(f"Script path: {sys.argv[0]}")

print(f"Test loud mode: {get_mode(['--loud'])}")

print(f"Uppercase greeting name: {name.upper()}")

print(f"Mode from loud flag: {get_mode(['--loud'])}")

print(f"Loud flag result: {get_mode(['program.py', '--loud'])}")

def get_argument(arguments, position, default=None):
    if len(arguments) > position:
        return arguments[position]
    return default

print(f"Optional name: {get_argument(['program.py'], 1, 'friend')}")

def has_flag(arguments, flag):
    return flag in arguments

print(f"Repeat option selected? {has_flag(['program.py', '--repeat'], '--repeat')}")

print(f"Loud option present? {has_flag(['lesson.py', '--loud'], '--loud')}")

def option_value(arguments, option):
    prefix = f'{option}='
    for argument in arguments:
        if argument.startswith(prefix):
            return argument[len(prefix):]
    return None
print(option_value(['--size=large'], '--size'))

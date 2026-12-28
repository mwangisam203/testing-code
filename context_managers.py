"""Topic 19: safely managing a resource with `with`."""


# Step 1: __file__ contains the path of the script currently running.
# Step 2: open that path in read mode; read mode is the default.
# Step 3: `with` keeps the file open only while its indented block runs.
with open(__file__, encoding="utf-8") as file:
    # Step 4: readline gets the first line. strip removes its newline.
    first_line = file.readline().strip()

# Step 5: leaving the block closes the file automatically, even if an error
# occurs. The saved string remains available because it is a separate value.
print(first_line)

# Extra tip:
# Context managers are best when something must be cleaned up afterwards:
# files, network connections, locks, temporary resources, and database sessions.

resource_name = "practice file"
print(f"Managed resource: {resource_name}")

print(f"Read first line safely: {first_line[:40]}")

print(f"Resource label length: {len(resource_name)}")

print(f"First line length: {len(first_line)}")

print(f"First line preview length: {len(first_line[:40])}")

print(f"Resource label: {resource_name.title()}")

print(f"Uppercase first line: {first_line.upper()}")

print(f"First line starts with a quote? {first_line.startswith(chr(34))}")

first_word = first_line.split()[0] if first_line.split() else ""
print(f"First word from file: {first_word}")

clean_first_line = first_line.strip()
print(f"Clean first line: {clean_first_line}")

def count_file_lines(path):
    with open(path, encoding="utf-8") as file:
        return sum(1 for line in file)

print(f"Lines in this example: {count_file_lines(__file__)}")

from io import StringIO
with StringIO('one\ntwo') as stream:
    first_line = stream.readline().strip()
print(first_line)

from contextlib import nullcontext
with nullcontext('ready') as status:
    print(f'Context status: {status}')

from contextlib import suppress
with suppress(KeyError):
    {'known': 1}['missing']
print('Expected missing-key error was suppressed.')

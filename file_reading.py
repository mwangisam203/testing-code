"""Topic 22: reading and writing files."""


filename = "learning_notes.txt"

# File thinking:
# A program's variables disappear when the program ends.
# Files let data survive after Python stops running.
notes = [
    "Functions keep repeated logic in one place.",
    "Classes group data with behavior.",
    "Validation protects the rest of the program.",
]

# `with` opens the file and closes it automatically when the block ends.
# "w" means write mode. It replaces the file if it already exists.
with open(filename, "w", encoding="utf-8") as file:
    for note in notes:
        file.write(note + "\n")

# "r" means read mode.
with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        # Lines from a file often include a newline at the end.
        # `strip()` removes that extra whitespace for cleaner printing.
        print(f"Note: {line.strip()}")


# Tip: append mode adds to the end instead of replacing the whole file.
with open(filename, "a", encoding="utf-8") as file:
    file.write("Appending keeps existing notes.\n")

# File mode quick guide:
# "r" reads an existing file.
# "w" writes a new file or replaces an old one.
# "a" appends to the end of a file.

with open(filename, "r", encoding="utf-8") as file:
    line_count = len(file.readlines())

print(f"Saved note lines: {line_count}")

has_saved_lines = line_count > 0
print(f"Notes contain lines? {has_saved_lines}")

print(f"Note line count as text: {str(line_count)}")

raw_lines = ['first\n', 'second\n']
clean_lines = [line.rstrip('\n') for line in raw_lines]
print(clean_lines)

paragraph = 'First line\nSecond line\n'
paragraph_lines = paragraph.splitlines()
print(f'Line count: {len(paragraph_lines)}')

from io import StringIO
with StringIO('alpha\nbeta\n') as sample_file:
    words_from_lines = [line.strip() for line in sample_file]
print(f'Lines read: {words_from_lines}')

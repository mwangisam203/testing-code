"""Topic 40: working with paths using pathlib."""


from pathlib import Path


current_file = Path(__file__)
project_folder = current_file.parent
notes_file = project_folder / "learning_notes.txt"

print(f"Current file: {current_file.name}")
print(f"Project folder: {project_folder}")
print(f"Notes path: {notes_file}")

# Path thinking:
# Old code often builds paths with string joining.
# `pathlib.Path` lets paths behave like objects instead.

if notes_file.exists():
    print("The notes file exists.")
else:
    print("The notes file does not exist yet.")


python_files = list(project_folder.glob("*.py"))
print(f"Python files found: {len(python_files)}")


# Tip: pathlib can read small text files directly.
if notes_file.exists():
    preview = notes_file.read_text(encoding="utf-8").splitlines()[0]
    print(f"First note preview: {preview}")

# Useful pathlib habits:
# - Path("folder") / "file.txt" builds a path safely.
# - `.exists()` checks if something is there.
# - `.glob("*.py")` searches for matching files.

print(f"Is project folder a directory? {project_folder.is_dir()}")

python_names = [path.name for path in python_files[:3]]
print(f"Sample Python files: {python_names}")

print(f"Notes file extension: {notes_file.suffix}")

print(f"Project folder name: {project_folder.name}")

python_file_count = sum(1 for path in python_files if path.is_file())
print(f"Python files counted: {python_file_count}")

print(f"Notes file name: {notes_file.name}")

print(f"Notes path is a file? {notes_file.is_file()}")

print(f"Project Python file count: {len(python_files)}")

if python_files:
    print(f"First Python file: {python_files[0].name}")

python_suffix_count = sum(path.suffix == ".py" for path in python_files)
print(f"Python suffix count: {python_suffix_count}")

print(f"Notes parent folder: {notes_file.parent.name}")

def list_python_files(folder):
    return sorted(folder.glob("*.py"))

print(f"Sorted Python file count: {len(list_python_files(project_folder))}")

def find_python_files(folder):
    return sorted(folder.glob("*.py"))

print(f"Files found by helper: {len(find_python_files(project_folder))}")

python_paths = find_python_files(project_folder)
print(f"First sorted path: {python_paths[0].name if python_paths else 'none'}")

from pathlib import Path
notes_path = Path('notes.txt')
print(f'File extension: {notes_path.suffix}')

from pathlib import Path
report_path = Path('reports/weekly.csv')
print(f'File name: {report_path.name}; stem: {report_path.stem}')

source_path = Path('data/notes.txt')
print(f'JSON version path: {source_path.with_suffix(".json")}')

project_file = Path('src/helpers/tools.py')
print(f'Containing folder: {project_file.parent}')

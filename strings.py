"""Topic 6: strings are immutable."""


message = "  learning Python  "

# String thinking:
# User input is often messy, so clean it before comparing or saving it.
# `strip()` removes outer spaces, then `title()` capitalizes words.
clean_message = message.strip().title()

# `split()` turns one string into a list of smaller strings.
words = clean_message.split()

print(clean_message)
print(words)

# String methods create new strings; they do not change the original.
print(f"Original: {message!r}")
# The `!r` shows hidden spaces, which is useful when debugging text.


email = "  MAYA@Example.COM "

# Example 2: normalize text before comparing it.
# This avoids treating "MAYA@Example.COM" and "maya@example.com" as different.
clean_email = email.strip().lower()
print(f"Clean email: {clean_email}")


sentence = "Python is fun because Python is readable"

# Example 3: replace text and join pieces back together.
# `replace` is useful for simple substitutions.
# `join` is useful when you already have a list of string pieces.
updated_sentence = sentence.replace("fun", "powerful")
slug = "-".join(updated_sentence.lower().split())

print(updated_sentence)
print(f"Slug: {slug}")

initials = "".join(word[0].upper() for word in clean_message.split())
print(f"Initials: {initials}")

word_count = len(words)
print(f"Word count: {word_count}")

has_python_suffix = clean_message.lower().endswith("python")
print(f"Ends with Python? {has_python_suffix}")

word_lengths = {word: len(word) for word in words}
print(f"Word lengths: {word_lengths}")

title_words = [word.title() for word in words]
print(f"Title case words: {title_words}")

character_count = len(clean_message)
print(f"Clean message characters: {character_count}")

space_count = message.count(" ")
print(f"Spaces in original message: {space_count}")

first_character = clean_message[0]
print(f"First cleaned character: {first_character}")

contains_python = "Python" in clean_message
print(f"Message mentions Python? {contains_python}")

email_domain = clean_email.split("@")[-1]
print(f"Email domain: {email_domain}")

reversed_message = clean_message[::-1]
print(f"Reversed message: {reversed_message}")

email_is_com = clean_email.endswith(".com")
print(f"Email uses .com? {email_is_com}")

def word_count(text):
    return len(text.split())

print(f"Sentence word count: {word_count('Python stays readable')}")

single_spaced = " ".join("   Python   is   fun   ".split())
print(f"Single spaced text: {single_spaced}")

username, separator, domain = 'maya@example.com'.partition('@')
print(f'Username: {username}; domain: {domain}')

file_name = 'report_final.csv'
print(f'CSV file? {file_name.endswith(".csv")}')

for label, amount in [('Tea', 3), ('Lunch', 12)]:
    print(f'{label:<8} ${amount:>5.2f}')

url = 'https://example.com'
site = url.removeprefix('https://')
print(f'Site without scheme: {site}')

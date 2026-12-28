"""Topic 23: saving structured data with JSON."""


import json


profile = {
    "name": "Maya",
    "skills": ["functions", "classes", "loops"],
    "is_learning": True,
}

filename = "profile.json"

# JSON thinking:
# Python dictionaries are great while a program is running.
# JSON is a common text format for saving or sharing that dictionary-shaped data.
with open(filename, "w", encoding="utf-8") as file:
    json.dump(profile, file, indent=2)

with open(filename, "r", encoding="utf-8") as file:
    loaded_profile = json.load(file)

print(f"{loaded_profile['name']} is learning:")

for skill in loaded_profile["skills"]:
    print(f"- {skill}")

# Updating JSON thinking:
# Loading JSON gives us normal Python data again, so we can change it like any
# other dictionary or list.
loaded_profile["skills"].append("json")
loaded_profile["last_topic"] = "saving data"

with open(filename, "w", encoding="utf-8") as file:
    json.dump(loaded_profile, file, indent=2)

print("Updated profile saved.")


required_keys = ["name", "skills", "is_learning"]
for key in required_keys:
    if key not in loaded_profile:
        print(f"Missing key: {key}")

# JSON supports simple data types:
# strings, numbers, booleans, None, lists, and dictionaries.
# It does not automatically save custom class objects unless you convert them.
# The common cycle is: load data, change it in Python, then save it again.

print(f"Skill count: {len(loaded_profile['skills'])}")

has_python_skill = "python" in loaded_profile["skills"]
print(f"Python skill recorded? {has_python_skill}")

print(f"Profile name: {loaded_profile['name']}")

sorted_skills = sorted(loaded_profile["skills"])
print(f"Sorted skills: {sorted_skills}")

profile_keys = sorted(loaded_profile.keys())
print(f"Profile keys: {profile_keys}")

print(f"Profile has a name? {'name' in loaded_profile}")

learning_status = loaded_profile.get("is_learning", False)
print(f"Learning status: {learning_status}")

skill_flags = {skill: True for skill in loaded_profile["skills"]}
print(f"Skill flags: {skill_flags}")

skill_total = len(loaded_profile.get("skills", []))
print(f"Skills in profile: {skill_total}")

profile_is_learning = loaded_profile.get("is_learning", False)
print(f"Profile learning flag: {profile_is_learning}")

profile_key_count = len(loaded_profile)
print(f"Profile field count: {profile_key_count}")

def missing_keys(data, required):
    return [key for key in required if key not in data]

print(f"Missing profile fields: {missing_keys(loaded_profile, required_keys)}")

def profile_has_skill(profile, wanted_skill):
    return wanted_skill.casefold() in {skill.casefold() for skill in profile.get("skills", [])}

print(f"Has Python skill? {profile_has_skill(loaded_profile, 'Python')}")

optional_keys = ["nickname", "graduation_year"]
print(f"Optional fields missing: {missing_keys(loaded_profile, optional_keys)}")

import json
small_profile = {'name': 'Ari', 'active': True}
print(json.dumps(small_profile, indent=2))

encoded_settings = '{"theme": "light", "alerts": false}'
decoded_settings = json.loads(encoded_settings)
print(f"Decoded theme: {decoded_settings['theme']}")

unsorted_data = {'zebra': 1, 'apple': 2}
print(f'Sorted JSON keys: {json.dumps(unsorted_data, sort_keys=True)}')

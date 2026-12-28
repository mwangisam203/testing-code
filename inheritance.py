"""Topic 13: class inheritance."""


class Animal:
    def speak(self):
        # Parent classes hold behavior that many child classes may share.
        return "Some sound"


class Dog(Animal):
    def speak(self):
        # Child classes can override methods when they need specific behavior.
        return "Woof!"


pet = Dog()
print(pet.speak())

# Dog inherits from Animal, then replaces the `speak` behavior.
# Inheritance thinking:
# Use it when objects have an "is a" relationship.
# A Dog is an Animal, so inheritance makes sense here.

print(f"Is pet an Animal? {isinstance(pet, Animal)}")

print(f"Animal sound: {Animal().speak()}")

print(f"Dog response: {pet.speak()}")

print(f"Pet is a dog? {isinstance(pet, Dog)}")

print(f"Dog sound ends with punctuation? {pet.speak().endswith('!')}")

print(f"Dog sound length: {len(pet.speak())}")

animal_sound = Animal().speak()
print(f"Parent sound: {animal_sound}")

print(f"Lowercase dog sound: {pet.speak().lower()}")

class Cat(Animal):
    def speak(self):
        return "Meow"

print(f"Cat sound: {Cat().speak()}")

class ServiceDog(Dog):
    def __init__(self, job):
        self.job = job

    def description(self):
        return f'{super().speak()} I help with {self.job}.'

helper_dog = ServiceDog('guiding')
print(helper_dog.description())

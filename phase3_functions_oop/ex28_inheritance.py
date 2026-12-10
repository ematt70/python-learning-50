"""
Exercise 28 — Inheritance

Task:
    Create a base class Animal with a speak() method.
    Create subclasses Dog and Cat that override speak().

Instructions:
    - Use class inheritance.
    - Instantiate each subclass and call speak().

Expected Output:
    Woof!
    Meow!
"""

class Animal:
    
    def speak(self):
        print("Hello!")

class Dog:

    def speak(self):
        print("Woof!")

class Cat:

    def speak(self):
        print("Meow!")

def main():
    # Write your code below:
#    animal = Animal()
    dog = Dog()
    cat = Cat()
#    animal.speak()
    dog.speak()
    cat.speak()

if __name__ == "__main__":
    main()

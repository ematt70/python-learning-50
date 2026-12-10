"""
Exercise 29 — Dunder Methods

Task:
    Create a Vector class that:
        - Stores x and y
        - Implements __str__
        - Implements __eq__
        - Implements __len__ (length rounded down)

Instructions:
    - __str__ should return "Vector(x, y)".
    - __eq__ should compare x and y.
    - __len__ should return int((x**2 + y**2)**0.5).

Expected Output:
    Vector(3, 4)
    False
    5
"""

class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self, x, y):
        print(f'Vector({x}, {y})')

    def __eq__(self, x, y):
        print(x == y)

    def __len__(self, x, y):
        print(int((x**2 + y**2)**0.5))

def main():
    # Write your code below:
    vector = Vector(3, 4)
    vector.__str__(3, 4)
    vector.__eq__(3, 4)
    vector.__len__(3, 4)

if __name__ == "__main__":
    main()

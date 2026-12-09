"""
Exercise 26 — Importing Modules

Task:
    Create two modules:
        - helpers.py containing a function add(a, b)
        - This file (ex26_modules.py) should import helpers and call add()

Instructions:
    - Create helpers.py in the same folder.
    - Write: def add(a, b): return a + b
    - Import using: import helpers
    - Call helpers.add(2, 3)

Expected Output:
    5
"""

import helpers

def main():
    # Write your code below:
    print(helpers.add(2, 3))

if __name__ == "__main__":
    main()

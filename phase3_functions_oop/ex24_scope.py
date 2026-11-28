"""
Exercise 24 — Scope & LEGB Rule

Task:
    Demonstrate Python's scope rules by:
        - Creating a global variable
        - Creating a function that defines a local variable
        - Printing both inside and outside the function

Instructions:
    - Show that local variables are not accessible globally.
    - Show that global variables ARE accessible inside functions.

Expected Output:
    Inside function: local=5, global=10
    Outside function: global=10
"""

global_value = 10

def local_func():
    local_value = 5
    print(f"Inside function: local={local_value}, global={global_value}")

def main():
    # Write your code below:

    local_func()
    print(f"Outside function: global={global_value}")


if __name__ == "__main__":
    main()

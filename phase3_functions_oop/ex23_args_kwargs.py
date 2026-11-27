"""
Exercise 23 — *args and **kwargs

Task:
    Write a function debug_print(*args, **kwargs) that:
        - Prints all positional arguments
        - Prints all keyword arguments

Instructions:
    - Loop through args.
    - Loop through kwargs.items().
    - Call the function with several mixed arguments.

Expected Output:
    Positional: 1
    Positional: 2
    Positional: 3
    Keyword: a=10
    Keyword: b=20
"""

def debug_print(*args, **kwargs):
    for arg in args:
        print(f"Positional: {arg}")
    for key, value in kwargs.items():
        print(f"Keyword: {key}={value}")


def main():
    # Write your code below:
    
    debug_print(1, 2, 3, a=10, b=10)

if __name__ == "__main__":
    main()

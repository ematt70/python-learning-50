"""
Exercise 25 — Lambda Functions

Task:
    Use a lambda function to sort a list of dictionaries by "age".

Instructions:
    - Use sorted(list, key=lambda item: item["age"]).
    - Print the sorted list.

Expected Output:
    [{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}]
"""

def main():
    # Write your code below:
    
    personDict = [
        {
        "name": "Alice",
        "age": 30,
        },
        {
        "name": "Charlie",
        "age": 35
        },
        {   
        "name": "Bob",
        "age": 25
        }
    ]


    print(sorted(personDict, key=lambda item: item['age']))

if __name__ == "__main__":
    main()

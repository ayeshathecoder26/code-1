"""
Exercise 2: Dictionaries and Dictionary Operations
=================================================

Task:
Practice working with dictionaries and their various operations.

Requirements:
1. Create a dictionary with different data types as values
2. Add, update, and remove dictionary entries
3. Use dictionary methods: keys(), values(), items()
4. Use get() method with default values
5. Create nested dictionaries
6. Use dictionary comprehensions
7. Merge dictionaries
8. Check for key existence and handle missing keys

Expected Output:
Person dictionary: {'name': 'John', 'age': 25, 'city': 'New York'}
After adding occupation: {'name': 'John', 'age': 25, 'city': 'New York', 'occupation': 'Engineer'}
After updating age: {'name': 'John', 'age': 26, 'city': 'New York', 'occupation': 'Engineer'}
After removing city: {'name': 'John', 'age': 26, 'occupation': 'Engineer'}

Dictionary methods:
Keys: dict_keys(['name', 'age', 'occupation'])
Values: dict_values(['John', 26, 'Engineer'])
Items: dict_items([('name', 'John'), ('age', 26), ('occupation', 'Engineer')])

Using get() method:
Name: John
Phone: Not available
Age: 26

Nested dictionary:
Student: {'name': 'Alice', 'grades': {'math': 95, 'science': 87, 'english': 92}}
Math grade: 95
All grades: {'math': 95, 'science': 87, 'english': 92}

Dictionary comprehension:
Squares: {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
Even squares: {0: 0, 2: 4, 4: 16}

Merged dictionaries:
{'a': 1, 'b': 2, 'c': 3, 'd': 4}

Key existence:
'name' exists: True
'phone' exists: False
"""

# TODO: Write your solution here
"""
Exercise 2 Solution: Data Types and Type Conversion
===================================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
Data types define what kind of data a variable can hold and what operations can be performed on it.
Understanding data types is crucial for writing correct and efficient programs. Python has several
built-in data types, each with specific characteristics and methods.

MIDDLE LAYER (Implementation & Logic):
Python is dynamically typed, meaning variables can change type during execution. We use the type()
function to check data types and various conversion functions to change between types. Each data type
has specific methods and behaviors.

INNER LAYER (Core Mechanics & Best Practices):
- Use type() to check data types
- Use conversion functions: int(), float(), str(), bool()
- Understand implicit vs explicit type conversion
- Know when type conversion might fail
- Use appropriate data types for your use case
"""

# OUTER LAYER: Exploring Python's built-in data types
# Understanding what types of data Python can handle

# MIDDLE LAYER: Creating variables of different types
# Each type has specific characteristics and uses

# INNER LAYER: Understanding the core data types and their representations

# 1. OUTER LAYER: Basic data types
# These are the fundamental building blocks of Python programs

# MIDDLE LAYER: Creating variables with different data types
age = 25                    # Integer: whole numbers
price = 19.99              # Float: decimal numbers
name = "Alice"             # String: text data
is_active = True           # Boolean: True or False

# INNER LAYER: Understanding type checking
# The type() function returns the class of the object

print("Type of age:", type(age))
print("Type of price:", type(price))
print("Type of name:", type(name))
print("Type of is_active:", type(is_active))

# 2. OUTER LAYER: Collection data types
# These can hold multiple values and are more complex

# MIDDLE LAYER: Creating collection types
numbers = [1, 2, 3, 4, 5]  # List: ordered, mutable collection
person = {"name": "Alice", "age": 25, "city": "New York"}  # Dictionary: key-value pairs
coordinates = (10, 20)     # Tuple: ordered, immutable collection

# INNER LAYER: Understanding collection characteristics
# Lists are mutable (can be changed), tuples are immutable (cannot be changed)
# Dictionaries store data as key-value pairs

print("Type of numbers:", type(numbers))
print("Type of person:", type(person))
print("Type of coordinates:", type(coordinates))

print("\n" + "="*40)
print("TYPE CONVERSION EXAMPLES")
print("="*40)

# OUTER LAYER: Type conversion
# Sometimes we need to convert data from one type to another

# MIDDLE LAYER: Using conversion functions
# Python provides built-in functions for type conversion

# String to integer
string_number = "123"
integer_number = int(string_number)
print(f"String '{string_number}' as integer: {integer_number}")

# Integer to string
number = 456
string_version = str(number)
print(f"Integer {number} as string: {string_version}")

# Float to integer (truncates decimal part)
float_number = 3.14
integer_version = int(float_number)
print(f"Float {float_number} as integer: {integer_version}")

# Boolean to string
boolean_value = True
string_boolean = str(boolean_value)
print(f"Boolean {boolean_value} as string: {string_boolean}")

# INNER LAYER: Understanding conversion behavior
# - int() truncates floats (removes decimal part)
# - str() converts any type to string representation
# - float() converts numbers to decimal format
# - bool() converts to True/False (empty values become False)

# OUTER LAYER: String validation and manipulation
# Checking string properties and transforming text

# MIDDLE LAYER: Using string methods for validation
# String methods help us check and manipulate text data

# Check if string contains only digits
test_string1 = "123"
test_string2 = "abc123"

print(f"'{test_string1}' is all digits: {test_string1.isdigit()}")
print(f"'{test_string2}' is all digits: {test_string2.isdigit()}")

# INNER LAYER: Understanding string methods
# .isdigit() returns True if all characters are digits
# .isalpha() checks for letters only
# .isalnum() checks for letters and digits

# OUTER LAYER: String case manipulation
# Converting text to different cases for consistency

# MIDDLE LAYER: Using case conversion methods
original_text = "Hello World"

print(f"Original: {original_text}")
print(f"Uppercase: {original_text.upper()}")
print(f"Lowercase: {original_text.lower()}")

# INNER LAYER: Understanding case methods
# .upper() converts all characters to uppercase
# .lower() converts all characters to lowercase
# .title() converts to title case (first letter of each word capitalized)
# .capitalize() converts first character to uppercase, rest to lowercase

print("\n" + "="*40)
print("ADVANCED TYPE CONVERSION")
print("="*40)

# OUTER LAYER: Complex type conversions
# Sometimes we need to convert between more complex types

# MIDDLE LAYER: Converting between collections
# Lists, tuples, and sets can be converted to each other

# List to tuple
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)
print(f"List {my_list} as tuple: {my_tuple}")

# Tuple to list
my_tuple2 = (6, 7, 8, 9, 10)
my_list2 = list(my_tuple2)
print(f"Tuple {my_tuple2} as list: {my_list2}")

# String to list (splitting)
sentence = "Hello World Python"
word_list = sentence.split()
print(f"String '{sentence}' as list: {word_list}")

# List to string (joining)
words = ["Python", "is", "awesome"]
sentence2 = " ".join(words)
print(f"List {words} as string: '{sentence2}'")

# INNER LAYER: Understanding collection conversions
# - tuple() creates immutable version of list
# - list() creates mutable version of tuple
# - .split() breaks string into list of words
# - .join() combines list elements into string

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. Python's built-in data types: int, float, str, bool, list, dict, tuple")
print("2. Using type() function to check data types")
print("3. Type conversion functions: int(), float(), str(), bool()")
print("4. String methods: .isdigit(), .upper(), .lower()")
print("5. Collection conversions: list(), tuple(), .split(), .join()")
print("6. Understanding when type conversion might fail")
print("="*50)
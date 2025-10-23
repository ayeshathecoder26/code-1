"""
Exercise 1 Solution: Basic Variables
====================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
This exercise teaches the fundamental concept of variables in Python - containers that hold data.
Variables are like labeled boxes where you store different types of information that your program
can use and manipulate. They form the foundation of all programming.

MIDDLE LAYER (Implementation & Logic):
We create variables using the assignment operator (=) and give them meaningful names.
Python is dynamically typed, meaning we don't need to declare the type - Python figures it out.
We can perform operations on these variables and use them in expressions.

INNER LAYER (Core Mechanics & Best Practices):
- Use descriptive variable names (snake_case convention)
- Choose appropriate data types for your data
- Understand that variables can be reassigned
- Use string formatting for clean output
- Remember that Python is case-sensitive
"""

# OUTER LAYER: Creating variables to store personal information
# This is the basic concept - storing data in named containers

# MIDDLE LAYER: Assigning different data types to variables
# Python automatically determines the type based on the value

# Personal information variables
name = "John Doe"                    # String: text data
age = 25                            # Integer: whole numbers
height = 1.75                       # Float: decimal numbers
is_student = True                   # Boolean: True or False

# INNER LAYER: Understanding the core mechanics
# Each variable has a name, value, and type

# Displaying variables with descriptive labels
print("Name:", name)
print("Age:", age)
print("Height:", height, "meters")
print("Is Student:", is_student)

# OUTER LAYER: Performing calculations with variables
# Variables can be used in mathematical expressions

# MIDDLE LAYER: Converting between units and performing calculations
# We use the variables in arithmetic operations

# Calculate age in days (approximate)
age_in_days = age * 365
print("Age in days:", age_in_days)

# Convert height to centimeters
height_cm = height * 100
print("Height in centimeters:", height_cm)

# INNER LAYER: Understanding the calculations
# Multiplication is performed before assignment
# The result is stored in a new variable

# OUTER LAYER: String formatting and concatenation
# Creating readable output by combining variables with text

# MIDDLE LAYER: Using f-strings for clean string formatting
# f-strings allow us to embed variables directly in strings

# Create a sentence using f-string formatting
introduction = f"Hello, I'm {name}, I'm {age} years old, and I'm {height} meters tall."
print("Introduction:", introduction)

# INNER LAYER: f-string syntax and variable interpolation
# The f before the string tells Python to interpret {variable} as actual values
# This is the most readable and efficient way to format strings in Python

# Additional examples of string formatting methods:

# Method 1: String concatenation (older method)
intro_concat = "Hello, I'm " + name + ", I'm " + str(age) + " years old."
print("Concatenation method:", intro_concat)

# Method 2: .format() method
intro_format = "Hello, I'm {}, I'm {} years old.".format(name, age)
print(".format() method:", intro_format)

# Method 3: % formatting (oldest method)
intro_percent = "Hello, I'm %s, I'm %d years old." % (name, age)
print("% formatting method:", intro_percent)

# INNER LAYER: Understanding different formatting approaches
# - Concatenation: Simple but requires type conversion
# - .format(): Flexible and readable
# - f-strings: Most modern and efficient (Python 3.6+)
# - % formatting: Legacy method, still works but less preferred

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. Variable assignment using = operator")
print("2. Python's dynamic typing system")
print("3. Different data types: str, int, float, bool")
print("4. Mathematical operations with variables")
print("5. String formatting with f-strings")
print("6. Variable naming conventions (snake_case)")
print("="*50)
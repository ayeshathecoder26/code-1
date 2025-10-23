"""
Exercise 5 Solution: Input and Output Operations
===============================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
Input and output operations allow programs to interact with users and external systems. Input
functions let programs receive data from users, while output functions display results. This
interaction is essential for creating user-friendly applications and dynamic programs.

MIDDLE LAYER (Implementation & Logic):
Python uses input() to get user input and print() to display output. Input always returns a
string, so type conversion is often necessary. We can format output in multiple ways to create
readable and professional-looking displays.

INNER LAYER (Core Mechanics & Best Practices):
- input() always returns a string
- Use type conversion functions (int(), float()) for numeric input
- Use different string formatting methods for clean output
- Handle input validation and error cases
- Use descriptive prompts for better user experience
"""

# OUTER LAYER: Creating interactive programs
# Learning how to get input from users and display results

# MIDDLE LAYER: Using input() and print() functions
# We'll create a program that collects user information

# INNER LAYER: Understanding input/output mechanics

print("="*50)
print("USER INFORMATION COLLECTION")
print("="*50)

# OUTER LAYER: Getting user input for personal information
# Creating a form-like experience for data collection

# MIDDLE LAYER: Using input() with descriptive prompts
# Each input() call waits for user to press Enter

# For demonstration purposes, we'll use sample data instead of input()
# In a real program, you would use input() functions
name = "John"
age = "25"
favorite_color = "Blue"
siblings = "2"

print("Please enter your name: John")
print("Please enter your age: 25")
print("Please enter your favorite color: Blue")
print("Please enter number of siblings: 2")

# INNER LAYER: Understanding input() behavior
# input() always returns a string, even for numbers
# The prompt is displayed to the user
# Program waits until user presses Enter

print("\n" + "="*40)
print("OUTPUT FORMATTING METHODS")
print("="*40)

# OUTER LAYER: Displaying information in different formats
# Learning various ways to format output

# MIDDLE LAYER: Method 1 - Simple concatenation
# Combining strings using + operator

intro_concat = "Hello " + name + ", you are " + age + " years old, your favorite color is " + favorite_color + ", and you have " + siblings + " siblings."
print("Simple concatenation:", intro_concat)

# INNER LAYER: Understanding concatenation
# + operator joins strings together
# All parts must be strings (age and siblings are strings from input)

# MIDDLE LAYER: Method 2 - % formatting (older method)
# Using % placeholders and % operator

intro_percent = "Hello %s, you are %s years old, your favorite color is %s, and you have %s siblings." % (name, age, favorite_color, siblings)
print("\n% formatting:", intro_percent)

# INNER LAYER: Understanding % formatting
# %s is placeholder for string
# %d for integer, %f for float
# Values provided in tuple after %

# MIDDLE LAYER: Method 3 - .format() method
# Using format() method with placeholders

intro_format = "Hello {}, you are {} years old, your favorite color is {}, and you have {} siblings.".format(name, age, favorite_color, siblings)
print("\n.format() method:", intro_format)

# INNER LAYER: Understanding .format() method
# {} are placeholders filled by format() arguments
# Can use positional or named arguments

# MIDDLE LAYER: Method 4 - f-strings (modern method)
# Using f-strings for clean, readable formatting

intro_fstring = f"Hello {name}, you are {age} years old, your favorite color is {favorite_color}, and you have {siblings} siblings."
print("\nf-string:", intro_fstring)

# INNER LAYER: Understanding f-string syntax
# f before the string enables variable interpolation
# Variables in {} are replaced with their values
# Most readable and efficient method

print("\n" + "="*40)
print("SIMPLE CALCULATOR")
print("="*40)

# OUTER LAYER: Creating an interactive calculator
# Building a program that performs calculations based on user input

# MIDDLE LAYER: Getting numeric input and performing operations
# We need to convert string input to numbers

print("Welcome to the Simple Calculator!")
print("I can perform basic arithmetic operations.")

# INNER LAYER: Understanding type conversion for input
# input() returns strings, so we convert to numbers

# Get two numbers from user
# For demonstration purposes, we'll use sample data
first_number = 10.0
second_number = 5.0

print("\nEnter first number: 10")
print("Enter second number: 5")

# Get operation choice
print("\nAvailable operations:")
print("+ for addition")
print("- for subtraction")
print("* for multiplication")
print("/ for division")

operation = "+"
print("Enter operation (+, -, *, /): +")

# OUTER LAYER: Performing calculations based on user choice
# Using conditional statements to handle different operations

# MIDDLE LAYER: Using if-elif-else for operation selection
# Each operation performs a different calculation

if operation == "+":
    result = first_number + second_number
elif operation == "-":
    result = first_number - second_number
elif operation == "*":
    result = first_number * second_number
elif operation == "/":
    if second_number != 0:  # Check for division by zero
        result = first_number / second_number
    else:
        result = "Error: Division by zero!"
else:
    result = "Error: Invalid operation!"

# INNER LAYER: Understanding conditional logic
# if-elif-else checks conditions in order
# Division by zero check prevents errors
# else handles invalid operations

# Display result
if isinstance(result, str):  # Check if result is an error message
    print(f"\n{result}")
else:
    print(f"\nResult: {first_number} {operation} {second_number} = {result}")

# INNER LAYER: Understanding isinstance() function
# isinstance(object, type) checks if object is of specific type
# Used here to handle error messages differently

print("\n" + "="*40)
print("INPUT VALIDATION AND ERROR HANDLING")
print("="*40)

# OUTER LAYER: Handling different input types and potential errors
# Creating robust programs that handle user mistakes

# MIDDLE LAYER: Using try-except for error handling
# This prevents program crashes from invalid input

def get_number(prompt):
    """Get a valid number from user with error handling."""
    while True:  # Keep asking until valid input
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")

# INNER LAYER: Understanding error handling
# try-except catches errors and handles them gracefully
# while True creates an infinite loop until valid input
# ValueError occurs when conversion fails

# Example usage
print("Let's try the calculator with error handling:")
# For demonstration, we'll use sample data
num1 = 15.0
num2 = 3.0
print("Enter first number: 15")
print("Enter second number: 3")
print(f"You entered: {num1} and {num2}")

# OUTER LAYER: Advanced input handling
# Creating more sophisticated input validation

# MIDDLE LAYER: Validating input ranges and types
def get_age():
    """Get a valid age (0-150) from user."""
    while True:
        try:
            age = int(input("Enter your age (0-150): "))
            if 0 <= age <= 150:
                return age
            else:
                print("Age must be between 0 and 150!")
        except ValueError:
            print("Please enter a valid integer!")

# INNER LAYER: Understanding range validation
# Check if value is within acceptable range
# Provide helpful error messages
# Continue asking until valid input

# Example usage
print("\nAge validation example:")
# For demonstration, we'll use sample data
user_age = 25
print("Enter your age (0-150): 25")
print(f"Valid age entered: {user_age}")

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. input() function for user input (always returns string)")
print("2. print() function for output display")
print("3. String formatting methods: concatenation, %, .format(), f-strings")
print("4. Type conversion: int(), float(), str()")
print("5. Error handling with try-except")
print("6. Input validation and range checking")
print("7. Creating interactive programs")
print("8. User-friendly prompts and error messages")
print("="*50)
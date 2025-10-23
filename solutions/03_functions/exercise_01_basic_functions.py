"""
Exercise 1 Solution: Basic Functions
====================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
Functions are reusable blocks of code that perform specific tasks. They help organize code,
avoid repetition, and make programs more modular and maintainable. Functions are fundamental
to creating clean, efficient, and scalable programs.

MIDDLE LAYER (Implementation & Logic):
Functions are defined using the def keyword followed by a name, parameters in parentheses,
and a colon. The function body is indented and can contain any valid Python code. Functions
can accept parameters, perform operations, and return values using the return statement.

INNER LAYER (Core Mechanics & Best Practices):
- Use descriptive function names (snake_case convention)
- Include docstrings to document function purpose
- Use meaningful parameter names
- Return values when appropriate
- Keep functions focused on single tasks
- Use type hints for better code documentation
"""

# OUTER LAYER: Creating reusable code blocks
# Learning how to define and use functions

# MIDDLE LAYER: Defining functions with different purposes
# We'll create various functions to demonstrate different concepts

# INNER LAYER: Understanding function syntax and structure

print("="*50)
print("BASIC FUNCTION DEFINITIONS")
print("="*50)

# OUTER LAYER: Simple function without parameters
# Learning the basic function structure

# MIDDLE LAYER: Creating a greeting function
# This function takes a name parameter and returns a greeting

def greet_person(name):
    """
    Greet a person by name.
    
    Args:
        name (str): The name of the person to greet
        
    Returns:
        str: A greeting message
    """
    return f"Hello, {name}!"

# INNER LAYER: Understanding function definition
# def: keyword to define a function
# greet_person: function name (descriptive)
# (name): parameter in parentheses
# return: statement to return a value
# Docstring: documentation for the function

# OUTER LAYER: Using functions
# Learning how to call functions and use their return values

# MIDDLE LAYER: Calling the function with different arguments
# We pass different names to see the function in action

print(greet_person("Alice"))
print(greet_person("Bob"))

# INNER LAYER: Understanding function calls
# function_name(argument) calls the function
# The argument is passed to the parameter
# The return value is used in the print statement

print("\n" + "="*40)
print("FUNCTIONS WITH CALCULATIONS")
print("="*40)

# OUTER LAYER: Creating functions that perform calculations
# Learning to use functions for mathematical operations

# MIDDLE LAYER: Creating a rectangle area calculator
# This function takes two parameters and returns the area

def calculate_rectangle_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Args:
        length (float): The length of the rectangle
        width (float): The width of the rectangle
        
    Returns:
        float: The area of the rectangle
    """
    return length * width

# INNER LAYER: Understanding multi-parameter functions
# Multiple parameters separated by commas
# Parameters can be used in calculations
# Return statement sends the result back

# Test the function with different dimensions
area1 = calculate_rectangle_area(5, 3)
print(f"Rectangle area (5 x 3): {area1}")

area2 = calculate_rectangle_area(10, 7)
print(f"Rectangle area (10 x 7): {area2}")

# OUTER LAYER: Creating functions with conditional logic
# Learning to use functions for decision-making

# MIDDLE LAYER: Creating a function to check if a number is even
# This function uses conditional logic and returns a boolean

def is_even(number):
    """
    Check if a number is even.
    
    Args:
        number (int): The number to check
        
    Returns:
        bool: True if even, False if odd
    """
    return number % 2 == 0

# INNER LAYER: Understanding boolean return values
# % operator gives remainder after division
# == operator compares values
# Even numbers have remainder 0 when divided by 2

# Test the function
test_numbers = [4, 7, 10, 15]
for num in test_numbers:
    result = is_even(num)
    print(f"Number {num} is {'even' if result else 'odd'}")

print("\n" + "="*40)
print("FUNCTIONS WITH MULTIPLE PARAMETERS")
print("="*40)

# OUTER LAYER: Working with functions that take multiple parameters
# Learning to handle complex function signatures

# MIDDLE LAYER: Creating a function to find the maximum of three numbers
# This function compares three values and returns the largest

def find_maximum(a, b, c):
    """
    Find the maximum of three numbers.
    
    Args:
        a (float): First number
        b (float): Second number
        c (float): Third number
        
    Returns:
        float: The maximum of the three numbers
    """
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# INNER LAYER: Understanding complex conditional logic
# Multiple conditions using and operator
# elif for additional conditions
# else for the final case

# Test the function
test_cases = [(10, 25, 15), (100, 50, 75), (5, 5, 5)]
for a, b, c in test_cases:
    maximum = find_maximum(a, b, c)
    print(f"Maximum of {a}, {b}, {c}: {maximum}")

print("\n" + "="*40)
print("FUNCTIONS WITH STRING PROCESSING")
print("="*40)

# OUTER LAYER: Creating functions that work with text
# Learning to process strings in functions

# MIDDLE LAYER: Creating a function to count vowels in a string
# This function processes each character in a string

def count_vowels(text):
    """
    Count the number of vowels in a string.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        int: The number of vowels found
    """
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# INNER LAYER: Understanding string processing in functions
# for loop iterates through each character
# in operator checks if character is in vowel string
# count += 1 increments the counter

# Test the function
test_strings = ["Hello World", "Python Programming", "AEIOU"]
for text in test_strings:
    vowel_count = count_vowels(text)
    print(f"Vowels in '{text}': {vowel_count}")

print("\n" + "="*40)
print("FUNCTIONS WITH MATHEMATICAL CONVERSIONS")
print("="*40)

# OUTER LAYER: Creating functions for unit conversions
# Learning to use functions for practical calculations

# MIDDLE LAYER: Creating a temperature conversion function
# This function converts Celsius to Fahrenheit

def celsius_to_fahrenheit(celsius):
    """
    Convert temperature from Celsius to Fahrenheit.
    
    Args:
        celsius (float): Temperature in Celsius
        
    Returns:
        float: Temperature in Fahrenheit
    """
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# INNER LAYER: Understanding mathematical formulas in functions
# Formula: F = (C × 9/5) + 32
# 9/5 is the conversion factor
# 32 is the offset between scales

# Test the function
temperatures = [0, 25, 100, -10]
for temp in temperatures:
    fahrenheit = celsius_to_fahrenheit(temp)
    print(f"Temperature {temp}°C = {fahrenheit}°F")

print("\n" + "="*40)
print("FUNCTIONS WITH DEFAULT PARAMETERS")
print("="*40)

# OUTER LAYER: Creating functions with optional parameters
# Learning to make functions more flexible

# MIDDLE LAYER: Creating a function with default values
# This function can work with or without certain parameters

def create_greeting(name, greeting="Hello", punctuation="!"):
    """
    Create a personalized greeting.
    
    Args:
        name (str): The name of the person
        greeting (str): The greeting word (default: "Hello")
        punctuation (str): The punctuation mark (default: "!")
        
    Returns:
        str: A personalized greeting
    """
    return f"{greeting}, {name}{punctuation}"

# INNER LAYER: Understanding default parameters
# Default values are assigned in the function definition
# Parameters with defaults must come after those without
# Default values are used when arguments are not provided

# Test the function with different argument combinations
print(create_greeting("Alice"))  # Uses all defaults
print(create_greeting("Bob", "Hi"))  # Uses default punctuation
print(create_greeting("Charlie", "Good morning", "."))  # Uses all arguments

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. Function definition: def function_name(parameters):")
print("2. Function calls: function_name(arguments)")
print("3. Return statements: return value")
print("4. Parameters and arguments")
print("5. Docstrings for documentation")
print("6. Functions with calculations and logic")
print("7. String processing in functions")
print("8. Default parameters for flexibility")
print("9. Functions as reusable code blocks")
print("="*50)
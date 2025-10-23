"""
Exercise 4 Solution: Numeric Operations
=======================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
Numeric operations form the mathematical foundation of programming. Understanding how to work with
numbers, perform calculations, and use mathematical functions is essential for solving real-world
problems. Python provides comprehensive support for both basic arithmetic and advanced mathematics.

MIDDLE LAYER (Implementation & Logic):
Python supports integers, floats, and complex numbers. We use arithmetic operators for basic
operations and built-in functions for common mathematical tasks. The math module provides
advanced mathematical functions. Understanding operator precedence is crucial for correct calculations.

INNER LAYER (Core Mechanics & Best Practices):
- Use appropriate numeric types (int vs float)
- Understand operator precedence and use parentheses when needed
- Use built-in functions for common operations
- Import math module for advanced functions
- Handle division carefully (regular vs floor division)
"""

# OUTER LAYER: Working with numbers and mathematical operations
# Understanding how to perform calculations in Python

# MIDDLE LAYER: Creating numeric variables and performing operations
# We'll explore basic arithmetic and advanced mathematical functions

# INNER LAYER: Understanding numeric types and operations

# 1. OUTER LAYER: Basic arithmetic operations
# Learning the fundamental mathematical operations

# MIDDLE LAYER: Creating variables and performing basic operations
a = 10
b = 3.5

print(f"a = {a}, b = {b}")

# INNER LAYER: Understanding arithmetic operators
# + addition, - subtraction, * multiplication, / division

# Basic arithmetic operations
addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b

print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")

# OUTER LAYER: Special division operations
# Understanding different types of division

# MIDDLE LAYER: Floor division and modulo operations
# These are useful for integer arithmetic

floor_division = a // b  # Floor division (integer result)
modulo = a % b          # Modulo (remainder)

print(f"Floor division: {floor_division}")
print(f"Modulo: {modulo}")

# INNER LAYER: Understanding floor division and modulo
# // returns the largest integer less than or equal to the division result
# % returns the remainder after division

# OUTER LAYER: Exponentiation and advanced operations
# Raising numbers to powers and other mathematical operations

# MIDDLE LAYER: Using the ** operator for exponentiation
exponentiation = a ** b
print(f"Exponentiation: {exponentiation}")

# INNER LAYER: Understanding exponentiation
# ** raises the first number to the power of the second
# Equivalent to pow(a, b)

print("\n" + "="*40)
print("BUILT-IN MATHEMATICAL FUNCTIONS")
print("="*40)

# OUTER LAYER: Using Python's built-in mathematical functions
# These functions are always available without importing

# MIDDLE LAYER: Exploring common mathematical functions
# abs(), round(), min(), max(), sum()

# Absolute value
negative_number = -5
absolute_value = abs(negative_number)
print(f"Absolute value of {negative_number}: {absolute_value}")

# Rounding
pi_approximation = 3.14159
rounded_pi = round(pi_approximation, 2)
print(f"Round {pi_approximation} to 2 decimal places: {rounded_pi}")

# INNER LAYER: Understanding built-in functions
# abs() returns the absolute value (removes negative sign)
# round(number, digits) rounds to specified decimal places

# OUTER LAYER: Working with collections of numbers
# Finding extremes and calculating sums

# MIDDLE LAYER: Using min(), max(), and sum() functions
numbers_list = [1, 5, 3, 9, 2]

minimum = min(numbers_list)
maximum = max(numbers_list)
total = sum(numbers_list)

print(f"Min of {numbers_list}: {minimum}")
print(f"Max of {numbers_list}: {maximum}")
print(f"Sum of {numbers_list}: {total}")

# INNER LAYER: Understanding collection functions
# min() and max() work with any iterable
# sum() adds all numbers in an iterable

print("\n" + "="*40)
print("OPERATOR PRECEDENCE")
print("="*40)

# OUTER LAYER: Understanding order of operations
# Mathematical expressions follow specific rules

# MIDDLE LAYER: Demonstrating operator precedence
# Multiplication and division before addition and subtraction

result1 = 2 + 3 * 4
result2 = (2 + 3) * 4

print(f"2 + 3 * 4 = {result1}")
print(f"(2 + 3) * 4 = {result2}")

# INNER LAYER: Understanding precedence rules
# 1. Parentheses ()
# 2. Exponentiation **
# 3. Multiplication *, Division /, Floor division //, Modulo %
# 4. Addition +, Subtraction -

print("\n" + "="*40)
print("ADVANCED MATHEMATICAL OPERATIONS")
print("="*40)

# OUTER LAYER: Using the math module for advanced operations
# Importing specialized mathematical functions

# MIDDLE LAYER: Importing and using the math module
import math

# INNER LAYER: Understanding module imports
# import math makes all math functions available
# We can also use: from math import sqrt, pow

# Square root
number = 16
square_root = math.sqrt(number)
print(f"Square root of {number}: {square_root}")

# Power function
base = 2
exponent = 8
power_result = math.pow(base, exponent)
print(f"{base} to the power of {exponent}: {power_result}")

# INNER LAYER: Understanding math module functions
# math.sqrt() calculates square root
# math.pow() raises to power (returns float)
# math.pi, math.e for mathematical constants

# OUTER LAYER: Additional mathematical functions
# Exploring more advanced mathematical operations

# Trigonometric functions (using radians)
angle_radians = math.pi / 4  # 45 degrees in radians
sin_value = math.sin(angle_radians)
cos_value = math.cos(angle_radians)

print(f"sin(π/4): {sin_value:.4f}")
print(f"cos(π/4): {cos_value:.4f}")

# Logarithmic functions
log_value = math.log(10)  # Natural logarithm
log10_value = math.log10(100)  # Base-10 logarithm

print(f"ln(10): {log_value:.4f}")
print(f"log₁₀(100): {log10_value:.4f}")

# INNER LAYER: Understanding advanced math functions
# math.sin(), math.cos() work with radians
# math.log() is natural logarithm, math.log10() is base-10
# .4f formats to 4 decimal places

print("\n" + "="*40)
print("PRACTICAL MATHEMATICAL EXAMPLES")
print("="*40)

# OUTER LAYER: Real-world mathematical applications
# Applying mathematical concepts to practical problems

# MIDDLE LAYER: Calculating area and circumference of a circle
radius = 5
area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print(f"Circle with radius {radius}:")
print(f"Area: {area:.2f}")
print(f"Circumference: {circumference:.2f}")

# INNER LAYER: Understanding geometric calculations
# Area = π × r², Circumference = 2 × π × r
# Using ** for exponentiation

# OUTER LAYER: Statistical calculations
# Computing basic statistics

# MIDDLE LAYER: Calculating mean and standard deviation
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Mean
mean = sum(data) / len(data)

# Standard deviation
variance = sum((x - mean) ** 2 for x in data) / len(data)
std_deviation = math.sqrt(variance)

print(f"Data: {data}")
print(f"Mean: {mean}")
print(f"Standard deviation: {std_deviation:.4f}")

# INNER LAYER: Understanding statistical calculations
# Mean = sum of values / number of values
# Variance = average of squared differences from mean
# Standard deviation = square root of variance

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. Basic arithmetic: +, -, *, /, //, %, **")
print("2. Built-in functions: abs(), round(), min(), max(), sum()")
print("3. Operator precedence and parentheses")
print("4. Math module: sqrt(), pow(), sin(), cos(), log()")
print("5. Mathematical constants: math.pi, math.e")
print("6. Real-world applications: geometry, statistics")
print("7. Number formatting with f-strings")
print("8. Understanding int vs float types")
print("="*50)
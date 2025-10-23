"""
Exercise 1 Solution: If-Else Statements
=======================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
Conditional statements allow programs to make decisions based on different conditions. They enable
programs to respond differently to various inputs and situations, making code dynamic and intelligent.
Understanding conditionals is fundamental to creating interactive and responsive programs.

MIDDLE LAYER (Implementation & Logic):
Python uses if, elif, and else keywords to create conditional logic. Conditions are evaluated as
boolean expressions (True or False). The program executes different code blocks based on which
condition is true. Logical operators (and, or, not) help create complex conditions.

INNER LAYER (Core Mechanics & Best Practices):
- Use meaningful condition expressions
- Understand boolean evaluation (truthy/falsy values)
- Use elif for multiple conditions
- Always handle the else case when appropriate
- Use parentheses for complex conditions
"""

# OUTER LAYER: Making decisions in programs
# Learning how to create conditional logic

# MIDDLE LAYER: Using if-else statements for decision making
# We'll create several examples of conditional logic

# INNER LAYER: Understanding boolean expressions and conditionals

print("="*50)
print("NUMBER CLASSIFICATION")
print("="*50)

# OUTER LAYER: Classifying numbers based on their value
# Creating a program that determines number properties

# MIDDLE LAYER: Using if-elif-else for multiple conditions
# We'll check if a number is positive, negative, or zero

def classify_number(number):
    """Classify a number as positive, negative, or zero."""
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"

# INNER LAYER: Understanding the if-elif-else structure
# if: first condition to check
# elif: additional conditions (can have multiple)
# else: default case when no conditions are true

# Test the function with different numbers
test_numbers = [5, -3, 0, 10, -7]

for num in test_numbers:
    result = classify_number(num)
    print(f"Number {num} is {result}")

print("\n" + "="*40)
print("GRADE CALCULATOR")
print("="*40)

# OUTER LAYER: Creating a grade calculation system
# Building a program that assigns letter grades

# MIDDLE LAYER: Using multiple elif conditions for grade ranges
# Each grade range has specific score boundaries

def calculate_grade(score):
    """Calculate letter grade based on numeric score."""
    if score >= 90 and score <= 100:
        return "A"
    elif score >= 80 and score < 90:
        return "B"
    elif score >= 70 and score < 80:
        return "C"
    elif score >= 60 and score < 70:
        return "D"
    elif score >= 0 and score < 60:
        return "F"
    else:
        return "Invalid score"

# INNER LAYER: Understanding compound conditions
# and operator: both conditions must be true
# or operator: either condition can be true
# not operator: reverses the condition

# Test the grade calculator
test_scores = [85, 92, 65, 78, 105, -5]

for score in test_scores:
    grade = calculate_grade(score)
    print(f"Score {score} gets grade: {grade}")

print("\n" + "="*40)
print("LEAP YEAR DETECTOR")
print("="*40)

# OUTER LAYER: Creating a leap year detection system
# Building logic to determine if a year is a leap year

# MIDDLE LAYER: Using nested conditions for complex logic
# Leap year rules require multiple conditions

def is_leap_year(year):
    """Determine if a year is a leap year."""
    # Leap year if divisible by 4
    if year % 4 == 0:
        # But not if divisible by 100
        if year % 100 == 0:
            # Unless also divisible by 400
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False

# INNER LAYER: Understanding nested conditions
# Conditions inside other conditions
# Each level adds more specificity
# % operator gives remainder (modulo)

# Test leap year detection
test_years = [2024, 1900, 2000, 2021, 1600, 1700]

for year in test_years:
    is_leap = is_leap_year(year)
    print(f"Year {year} is {'a leap year' if is_leap else 'not a leap year'}")

print("\n" + "="*40)
print("AUTHENTICATION SYSTEM")
print("="*40)

# OUTER LAYER: Creating a simple authentication system
# Building a program that checks user credentials

# MIDDLE LAYER: Using multiple conditions for authentication
# We'll check both username and password

def authenticate_user(username, password):
    """Check if username and password are correct."""
    # Define correct credentials
    correct_username = "admin"
    correct_password = "password123"
    
    # Check both username and password
    if username == correct_username and password == correct_password:
        return True
    else:
        return False

# INNER LAYER: Understanding logical operators
# and: both conditions must be true
# or: either condition can be true
# not: reverses the condition

# Test authentication
print("Authentication Test 1:")
username1 = "admin"
password1 = "password123"
if authenticate_user(username1, password1):
    print("Access granted!")
else:
    print("Access denied!")

print("\nAuthentication Test 2:")
username2 = "user"
password2 = "wrong"
if authenticate_user(username2, password2):
    print("Access granted!")
else:
    print("Access denied!")

print("\n" + "="*40)
print("ADVANCED CONDITIONAL EXAMPLES")
print("="*40)

# OUTER LAYER: Exploring more complex conditional scenarios
# Learning advanced conditional patterns

# MIDDLE LAYER: Using ternary operators for simple conditions
# A concise way to write simple if-else statements

age = 20
status = "adult" if age >= 18 else "minor"
print(f"Age {age}: {status}")

# INNER LAYER: Understanding ternary operator syntax
# value_if_true if condition else value_if_false
# More concise than full if-else blocks

# OUTER LAYER: Working with multiple conditions
# Creating complex decision trees

# MIDDLE LAYER: Using logical operators for complex conditions
def check_weather_activity(temperature, is_sunny, is_weekend):
    """Suggest activity based on weather and day."""
    if temperature > 25 and is_sunny:
        if is_weekend:
            return "Go to the beach!"
        else:
            return "Take a walk in the park"
    elif temperature < 10:
        return "Stay indoors with hot chocolate"
    elif is_sunny:
        return "Go for a bike ride"
    else:
        return "Visit a museum"

# INNER LAYER: Understanding complex condition evaluation
# Multiple conditions with and/or operators
# Nested conditions for more specific logic

# Test weather activity suggestions
weather_conditions = [
    (30, True, True),   # Hot, sunny, weekend
    (15, True, False),  # Cool, sunny, weekday
    (5, False, True),   # Cold, cloudy, weekend
    (20, False, False)  # Mild, cloudy, weekday
]

for temp, sunny, weekend in weather_conditions:
    activity = check_weather_activity(temp, sunny, weekend)
    day_type = "weekend" if weekend else "weekday"
    weather = "sunny" if sunny else "cloudy"
    print(f"Temp: {temp}°C, {weather}, {day_type} -> {activity}")

print("\n" + "="*40)
print("TRUTHY AND FALSY VALUES")
print("="*40)

# OUTER LAYER: Understanding Python's truth evaluation
# Learning what Python considers True or False

# MIDDLE LAYER: Demonstrating truthy and falsy values
# Python has specific rules for what evaluates to True/False

def check_truthiness(value, name):
    """Check if a value is truthy or falsy."""
    if value:
        print(f"{name} ({value}) is truthy")
    else:
        print(f"{name} ({value}) is falsy")

# INNER LAYER: Understanding Python's truth evaluation
# Falsy values: False, 0, 0.0, "", [], {}, None
# Everything else is truthy

# Test different values
check_truthiness(True, "True")
check_truthiness(False, "False")
check_truthiness(1, "1")
check_truthiness(0, "0")
check_truthiness("hello", '"hello"')
check_truthiness("", '""')
check_truthiness([1, 2, 3], "[1, 2, 3]")
check_truthiness([], "[]")
check_truthiness(None, "None")

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. if-elif-else structure for conditional logic")
print("2. Boolean expressions and logical operators (and, or, not)")
print("3. Nested conditions for complex logic")
print("4. Ternary operator for simple conditions")
print("5. Truthy and falsy values in Python")
print("6. Comparison operators (==, !=, <, >, <=, >=)")
print("7. Modulo operator (%) for divisibility checks")
print("8. Creating user-friendly conditional programs")
print("="*50)
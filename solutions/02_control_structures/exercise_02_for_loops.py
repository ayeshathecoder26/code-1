"""
Exercise 2 Solution: For Loops
==============================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
For loops allow programs to repeat operations multiple times, making code efficient and reducing
repetition. They're essential for processing collections of data, performing calculations, and
creating patterns. Understanding loops is crucial for handling large datasets and automating tasks.

MIDDLE LAYER (Implementation & Logic):
Python's for loop iterates over sequences (lists, strings, ranges, etc.). The loop variable takes
on each value in the sequence, and the code block executes for each iteration. The range() function
is commonly used to generate sequences of numbers for counting and indexing.

INNER LAYER (Core Mechanics & Best Practices):
- Use descriptive loop variable names
- Understand range() function parameters (start, stop, step)
- Use enumerate() when you need both index and value
- Consider using list comprehensions for simple transformations
- Be careful with nested loops (performance implications)
"""

# OUTER LAYER: Repeating operations efficiently
# Learning how to use loops to avoid code repetition

# MIDDLE LAYER: Using for loops with different sequences
# We'll explore various ways to use for loops

# INNER LAYER: Understanding loop mechanics and iteration

print("="*50)
print("BASIC FOR LOOPS")
print("="*50)

# OUTER LAYER: Counting and iterating through numbers
# Learning the fundamental concept of repetition

# MIDDLE LAYER: Using range() function to generate number sequences
# range() creates a sequence of numbers

print("Numbers 1 to 10:", end=" ")
for i in range(1, 11):  # range(start, stop) - stop is exclusive
    print(i, end=" ")
print()  # New line after the loop

# INNER LAYER: Understanding range() function
# range(start, stop) generates numbers from start to stop-1
# end=" " keeps output on same line
# print() after loop adds newline

# OUTER LAYER: Working with even numbers
# Learning to process specific subsets of data

# MIDDLE LAYER: Using range() with step parameter
# range(start, stop, step) allows custom increments

print("Even numbers 2 to 20:", end=" ")
for i in range(2, 21, 2):  # Start at 2, go to 20, step by 2
    print(i, end=" ")
print()

# INNER LAYER: Understanding step parameter
# range(2, 21, 2) generates: 2, 4, 6, 8, 10, 12, 14, 16, 18, 20
# Step of 2 means increment by 2 each time

print("\n" + "="*40)
print("MULTIPLICATION TABLE")
print("="*40)

# OUTER LAYER: Creating structured output with loops
# Learning to format repetitive calculations

# MIDDLE LAYER: Using loops to create multiplication table
# We'll create a table for the number 5

number = 5
print(f"Multiplication table for {number}:")
for i in range(1, 11):  # 1 to 10
    result = number * i
    print(f"{number} x {i} = {result}")

# INNER LAYER: Understanding formatted output in loops
# f-strings allow clean formatting of calculations
# Each iteration creates one line of the table

print("\n" + "="*40)
print("ITERATING THROUGH LISTS")
print("="*40)

# OUTER LAYER: Processing collections of data
# Learning to work with lists and other sequences

# MIDDLE LAYER: Using for loops with lists
# The loop variable takes each list element in order

fruits = ["apple", "banana", "orange", "grape"]
print("Fruits:", end=" ")
for fruit in fruits:
    print(fruit, end=" ")
print()

# INNER LAYER: Understanding list iteration
# fruit variable takes each string in the list
# Order is preserved (first to last)

# OUTER LAYER: Counting specific elements
# Learning to analyze data within loops

# MIDDLE LAYER: Using conditional logic inside loops
# We'll count vowels in a string

def count_vowels(text):
    """Count the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# INNER LAYER: Understanding character iteration
# Strings are sequences, so we can iterate character by character
# in operator checks if character is in vowel string
# count += 1 is shorthand for count = count + 1

text = "Hello World"
vowel_count = count_vowels(text)
print(f"Vowels in '{text}': {vowel_count}")

print("\n" + "="*40)
print("CREATING PATTERNS")
print("="*40)

# OUTER LAYER: Creating visual patterns with loops
# Learning to use loops for artistic output

# MIDDLE LAYER: Using nested loops to create patterns
# Outer loop controls rows, inner loop controls columns

print("Pattern:")
for i in range(1, 6):  # 5 rows
    for j in range(i):  # i stars in each row
        print("*", end="")
    print()  # New line after each row

# INNER LAYER: Understanding nested loops
# Outer loop: i goes from 1 to 5 (rows)
# Inner loop: j goes from 0 to i-1 (stars per row)
# First row: 1 star, second row: 2 stars, etc.

print("\n" + "="*40)
print("RANGE FUNCTION VARIATIONS")
print("="*40)

# OUTER LAYER: Understanding different ways to use range()
# Learning the flexibility of the range function

# MIDDLE LAYER: Demonstrating different range() parameters
# range() can take 1, 2, or 3 arguments

print("range(5):", end=" ")
for i in range(5):  # 0 to 4
    print(i, end=" ")
print()

print("range(2, 8):", end=" ")
for i in range(2, 8):  # 2 to 7
    print(i, end=" ")
print()

print("range(0, 10, 2):", end=" ")
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    print(i, end=" ")
print()

# INNER LAYER: Understanding range() parameters
# range(stop): 0 to stop-1
# range(start, stop): start to stop-1
# range(start, stop, step): start to stop-1, increment by step

print("\n" + "="*40)
print("ITERATING THROUGH DICTIONARIES")
print("="*40)

# OUTER LAYER: Working with key-value pairs
# Learning to process dictionary data

# MIDDLE LAYER: Using for loops with dictionaries
# We can iterate over keys, values, or both

person = {"name": "John", "age": 25, "city": "New York"}

print("Dictionary iteration:")
for key in person:  # Iterate over keys
    print(f"{key}: {person[key]}")

# Alternative method using .items()
print("\nUsing .items():")
for key, value in person.items():  # Iterate over key-value pairs
    print(f"{key}: {value}")

# INNER LAYER: Understanding dictionary iteration
# for key in dict: iterates over keys
# dict[key] accesses the value for each key
# .items() returns key-value pairs as tuples
# Unpacking: key, value = (key, value)

print("\n" + "="*40)
print("ENUMERATE FUNCTION")
print("="*40)

# OUTER LAYER: Getting both index and value
# Learning to track position while iterating

# MIDDLE LAYER: Using enumerate() for index and value
# enumerate() returns (index, value) pairs

fruits = ["apple", "banana", "orange", "grape"]
print("Fruits with indices:")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# INNER LAYER: Understanding enumerate()
# enumerate(sequence) returns (index, value) tuples
# Unpacking: index, fruit = (0, "apple"), (1, "banana"), etc.
# Useful when you need both position and content

print("\n" + "="*40)
print("LIST COMPREHENSIONS")
print("="*40)

# OUTER LAYER: Creating lists efficiently
# Learning concise ways to create lists

# MIDDLE LAYER: Using list comprehensions
# A concise way to create lists with loops

# Traditional way
squares_traditional = []
for i in range(1, 6):
    squares_traditional.append(i ** 2)

# List comprehension way
squares_comprehension = [i ** 2 for i in range(1, 6)]

print("Squares (traditional):", squares_traditional)
print("Squares (comprehension):", squares_comprehension)

# INNER LAYER: Understanding list comprehensions
# [expression for variable in sequence]
# More concise and often faster than traditional loops
# Expression is applied to each element

# List comprehension with condition
even_squares = [i ** 2 for i in range(1, 11) if i % 2 == 0]
print("Even squares:", even_squares)

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. for loop syntax: for variable in sequence:")
print("2. range() function: range(start, stop, step)")
print("3. Iterating through lists, strings, and dictionaries")
print("4. Nested loops for patterns and complex structures")
print("5. enumerate() for getting index and value")
print("6. List comprehensions for concise list creation")
print("7. String formatting in loops")
print("8. Conditional logic within loops")
print("="*50)
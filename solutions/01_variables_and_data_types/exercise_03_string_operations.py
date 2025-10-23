"""
Exercise 3 Solution: String Operations
======================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
Strings are sequences of characters and are one of the most commonly used data types in Python.
String operations allow us to manipulate, search, and transform text data. Understanding string
operations is essential for text processing, data cleaning, and user interaction.

MIDDLE LAYER (Implementation & Logic):
Python strings are immutable, meaning they cannot be changed in place. Instead, string methods
return new strings. We use various string methods to perform operations like searching, splitting,
replacing, and formatting. String indexing and slicing allow us to access specific parts of strings.

INNER LAYER (Core Mechanics & Best Practices):
- Strings are indexed starting from 0
- Use string methods for common operations
- Understand the difference between methods that modify vs. return new strings
- Use string formatting for clean output
- Remember that strings are case-sensitive
"""

# OUTER LAYER: Working with text data
# Strings are fundamental for handling text in programs

# MIDDLE LAYER: Creating and manipulating strings
# We'll explore various string operations and methods

# INNER LAYER: Understanding string properties and methods

# 1. OUTER LAYER: Basic string creation and properties
# Understanding how to work with string data

# MIDDLE LAYER: Creating a string and exploring its properties
full_name = "John Doe"

# INNER LAYER: String indexing and length
# Strings are sequences, so we can access individual characters

print("Full name:", full_name)
print("Length:", len(full_name))

# OUTER LAYER: Finding specific characters in strings
# Locating positions of characters or substrings

# MIDDLE LAYER: Using find() method to locate characters
# The find() method returns the index of the first occurrence

space_index = full_name.find(" ")
print("Index of first space:", space_index)

# INNER LAYER: Understanding string indexing
# Index 0 is the first character, spaces count as characters
# find() returns -1 if the substring is not found

# OUTER LAYER: Splitting strings into parts
# Breaking strings into smaller pieces for processing

# MIDDLE LAYER: Using split() method to separate words
# split() without arguments splits on whitespace

name_parts = full_name.split()
first_name = name_parts[0]
last_name = name_parts[1]

print("First name:", first_name)
print("Last name:", last_name)

# INNER LAYER: Understanding split() behavior
# split() returns a list of strings
# We access list elements using indexing [0], [1], etc.

# OUTER LAYER: String replacement and modification
# Changing parts of strings to create new versions

# MIDDLE LAYER: Using replace() method to substitute characters
# replace() creates a new string with substitutions

name_with_underscores = full_name.replace(" ", "_")
print("With underscores:", name_with_underscores)

# INNER LAYER: Understanding replace() method
# replace(old, new) replaces all occurrences of old with new
# The original string remains unchanged (strings are immutable)

# OUTER LAYER: String validation and checking
# Determining properties of strings

# MIDDLE LAYER: Using startswith() and endswith() methods
# These methods check if strings begin or end with specific text

print("Starts with 'J':", full_name.startswith("J"))
print("Ends with 'e':", full_name.endswith("e"))

# INNER LAYER: Understanding string checking methods
# startswith() and endswith() return boolean values
# They are case-sensitive

# OUTER LAYER: String cleaning and formatting
# Removing unwanted characters and standardizing text

# MIDDLE LAYER: Using strip() method to remove whitespace
# strip() removes leading and trailing whitespace

messy_string = "  Hello World  "
cleaned_string = messy_string.strip()
print("Stripped:", cleaned_string)

# INNER LAYER: Understanding strip() variations
# strip() removes whitespace from both ends
# lstrip() removes from left, rstrip() removes from right

# OUTER LAYER: Joining strings together
# Combining multiple strings into one

# MIDDLE LAYER: Using join() method to combine strings
# join() is called on the separator string

words = ["This", "is", "a", "sample", "sentence"]
joined_sentence = " ".join(words)
print("Joined:", joined_sentence)

# INNER LAYER: Understanding join() method
# join() takes a list of strings and combines them
# The string before .join() becomes the separator

print("\n" + "="*40)
print("MULTI-LINE STRINGS")
print("="*40)

# OUTER LAYER: Working with multi-line text
# Handling text that spans multiple lines

# MIDDLE LAYER: Creating multi-line strings using triple quotes
# Triple quotes preserve line breaks and formatting

multi_line_text = """Line 1
Line 2
Line 3"""

print("Multi-line string:")
print(multi_line_text)

# INNER LAYER: Understanding multi-line string behavior
# Triple quotes (""" or ''') create multi-line strings
# Line breaks are preserved exactly as written

# OUTER LAYER: String splitting and line processing
# Breaking multi-line strings into individual lines

# MIDDLE LAYER: Using splitlines() method
# splitlines() splits on line breaks

lines = multi_line_text.splitlines()
print("Number of lines:", len(lines))
for i, line in enumerate(lines, 1):
    print(f"Line {i}: {line}")

# INNER LAYER: Understanding splitlines() method
# splitlines() returns a list of lines
# enumerate() provides both index and value

print("\n" + "="*40)
print("STRING FORMATTING")
print("="*40)

# OUTER LAYER: Creating formatted output
# Combining variables with text in readable ways

# MIDDLE LAYER: Using f-strings for formatting
# f-strings are the most modern and readable way

name = "John"
age = 25
formatted_string = f"Hello, my name is {name} and I am {age} years old."
print("Formatted string:", formatted_string)

# INNER LAYER: Understanding f-string syntax
# f before the string enables variable interpolation
# Variables in {} are replaced with their values

# OUTER LAYER: Working with special characters
# Handling characters that have special meaning

# MIDDLE LAYER: Using raw strings for special characters
# Raw strings treat backslashes as literal characters

raw_string = r"This is a raw string with \n and \t"
print("Raw string:", raw_string)

# INNER LAYER: Understanding raw strings
# r before the string prevents escape sequence interpretation
# Useful for file paths, regular expressions, etc.

print("\n" + "="*40)
print("ADVANCED STRING OPERATIONS")
print("="*40)

# OUTER LAYER: Complex string manipulation
# Combining multiple string operations

# MIDDLE LAYER: Chaining string methods
# Methods can be chained together for complex operations

text = "  Hello World  "
processed_text = text.strip().lower().replace(" ", "_")
print(f"Original: '{text}'")
print(f"Processed: '{processed_text}'")

# INNER LAYER: Understanding method chaining
# Methods are applied from left to right
# Each method returns a new string

# OUTER LAYER: String slicing and indexing
# Extracting specific parts of strings

# MIDDLE LAYER: Using slice notation
# [start:end:step] syntax for extracting substrings

sample_text = "Python Programming"
print(f"First 6 characters: {sample_text[:6]}")
print(f"Last 11 characters: {sample_text[-11:]}")
print(f"Every 2nd character: {sample_text[::2]}")
print(f"Reverse: {sample_text[::-1]}")

# INNER LAYER: Understanding slice notation
# [start:end:step] where start is inclusive, end is exclusive
# Negative indices count from the end
# ::2 means every second character
# ::-1 means reverse order

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. String methods: find(), split(), replace(), startswith(), endswith()")
print("2. String cleaning: strip(), lstrip(), rstrip()")
print("3. String joining: join() method")
print("4. Multi-line strings with triple quotes")
print("5. String formatting with f-strings")
print("6. Raw strings for special characters")
print("7. Method chaining for complex operations")
print("8. String slicing with [start:end:step]")
print("9. String immutability (methods return new strings)")
print("="*50)
"""
Exercise 1 Solution: Lists and List Operations
==============================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
Lists are ordered collections of items that can be modified. They're one of Python's most
versatile data structures, allowing you to store multiple values in a single variable.
Lists are essential for handling collections of data, implementing algorithms, and building
complex data structures.

MIDDLE LAYER (Implementation & Logic):
Lists are created using square brackets [] and can contain any data type. They support
indexing, slicing, and various methods for manipulation. Lists are mutable, meaning you
can change their contents after creation. They maintain order and allow duplicate values.

INNER LAYER (Core Mechanics & Best Practices):
- Use descriptive variable names for lists
- Understand zero-based indexing
- Use list methods appropriately
- Consider performance implications of operations
- Use list comprehensions for efficiency
- Be careful with list references and copies
"""

# OUTER LAYER: Working with ordered collections
# Learning how to create and manipulate lists

# MIDDLE LAYER: Creating lists and performing operations
# We'll explore various list operations and methods

# INNER LAYER: Understanding list mechanics and indexing

print("="*50)
print("BASIC LIST OPERATIONS")
print("="*50)

# OUTER LAYER: Creating and displaying lists
# Learning the fundamental list operations

# MIDDLE LAYER: Creating a list and showing basic operations
numbers = [1, 2, 3, 4, 5]
print(f"Original list: {numbers}")

# INNER LAYER: Understanding list creation
# Square brackets [] create a list
# Items separated by commas
# Can contain any data type

# OUTER LAYER: Adding elements to lists
# Learning to modify lists by adding items

# MIDDLE LAYER: Using append() method to add elements
# append() adds one item to the end of the list

numbers.append(6)
print(f"After append(6): {numbers}")

# INNER LAYER: Understanding append() method
# append(item) adds item to the end
# Modifies the original list (mutable)
# Returns None (no return value)

# OUTER LAYER: Inserting elements at specific positions
# Learning to add items at any position

# MIDDLE LAYER: Using insert() method
# insert(index, item) adds item at specific position

numbers.insert(0, 0)  # Insert 0 at the beginning
print(f"After insert(0, 0): {numbers}")

# INNER LAYER: Understanding insert() method
# insert(index, item) shifts existing elements
# Index 0 means beginning of list
# Other elements move to make room

# OUTER LAYER: Removing elements from lists
# Learning to delete items from lists

# MIDDLE LAYER: Using remove() method
# remove(item) removes first occurrence of item

numbers.remove(3)  # Remove the first occurrence of 3
print(f"After remove(3): {numbers}")

# INNER LAYER: Understanding remove() method
# remove(item) finds and removes first occurrence
# Raises ValueError if item not found
# Other elements shift to fill gap

# OUTER LAYER: Popping elements from lists
# Learning to remove and return elements

# MIDDLE LAYER: Using pop() method
# pop() removes and returns last element
# pop(index) removes and returns element at index

popped_element = numbers.pop()  # Remove and return last element
print(f"Popped element: {popped_element}")
print(f"List after pop(): {numbers}")

# INNER LAYER: Understanding pop() method
# pop() without index removes last element
# pop(index) removes element at specific index
# Returns the removed element
# List becomes shorter

print("\n" + "="*40)
print("LIST SLICING")
print("="*40)

# OUTER LAYER: Accessing parts of lists
# Learning to work with list segments

# MIDDLE LAYER: Using slicing to access list parts
# [start:end:step] syntax for slicing

print("Slicing examples:")
print(f"First 3 elements: {numbers[:3]}")
print(f"Last 3 elements: {numbers[-3:]}")
print(f"Every 2nd element: {numbers[::2]}")
print(f"Reversed list: {numbers[::-1]}")

# INNER LAYER: Understanding slice notation
# [start:end:step] where start is inclusive, end is exclusive
# [:3] means from beginning to index 2
# [-3:] means last 3 elements
# [::2] means every 2nd element
# [::-1] means reverse order

print("\n" + "="*40)
print("MIXED DATA TYPES")
print("="*40)

# OUTER LAYER: Working with heterogeneous lists
# Learning that lists can contain different data types

# MIDDLE LAYER: Creating lists with mixed data types
# Lists can contain any combination of data types

mixed_list = [1, "hello", 3.14, True, [1, 2, 3]]
print(f"Mixed data types: {mixed_list}")

# INNER LAYER: Understanding mixed data types
# Lists can contain integers, strings, floats, booleans
# Can even contain other lists (nested lists)
# Each element maintains its original type

print("\n" + "="*40)
print("LIST COMPREHENSIONS")
print("="*40)

# OUTER LAYER: Creating lists efficiently
# Learning concise ways to create lists

# MIDDLE LAYER: Using list comprehensions
# A concise way to create lists with loops

# Traditional way to create squares
squares_traditional = []
for i in range(6):
    squares_traditional.append(i ** 2)

# List comprehension way
squares_comprehension = [i ** 2 for i in range(6)]

print(f"Squares: {squares_comprehension}")

# INNER LAYER: Understanding list comprehensions
# [expression for variable in sequence]
# More concise and often faster than traditional loops
# Expression is applied to each element

# List comprehension with condition
even_numbers = [i for i in range(11) if i % 2 == 0]
print(f"Even numbers: {even_numbers}")

# List comprehension with string processing
words = ["hello", "world", "python", "programming"]
filtered_words = [word for word in words if len(word) > 5]
print(f"Filtered words: {filtered_words}")

print("\n" + "="*40)
print("LIST SORTING AND REVERSING")
print("="*40)

# OUTER LAYER: Organizing list data
# Learning to sort and reverse lists

# MIDDLE LAYER: Using sort() and reverse() methods
# These methods modify the original list

numbers_to_sort = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Original: {numbers_to_sort}")

# Sort the list
numbers_to_sort.sort()
print(f"Sorted: {numbers_to_sort}")

# Reverse the list
numbers_to_sort.reverse()
print(f"Reversed: {numbers_to_sort}")

# INNER LAYER: Understanding sort and reverse
# sort() arranges elements in ascending order
# reverse() reverses the order of elements
# Both methods modify the original list
# Use sorted() and reversed() for new lists

print("\n" + "="*40)
print("LIST SEARCHING AND COUNTING")
print("="*40)

# OUTER LAYER: Finding elements in lists
# Learning to search and count in lists

# MIDDLE LAYER: Using index() and count() methods
# These methods help find and count elements

search_list = [1, 2, 3, 2, 4, 2, 5]
print(f"List: {search_list}")

# Find index of element
try:
    index = search_list.index(2)
    print(f"Element 2 found at index: {index}")
except ValueError:
    print("Element not found")

# Count occurrences
count = search_list.count(2)
print(f"Count of 2: {count}")

# INNER LAYER: Understanding search methods
# index(item) returns first occurrence index
# Raises ValueError if item not found
# count(item) returns number of occurrences
# Always returns 0 if item not found

print("\n" + "="*40)
print("LIST METHODS SUMMARY")
print("="*40)

# OUTER LAYER: Understanding all list methods
# Learning the complete set of list operations

# MIDDLE LAYER: Demonstrating various list methods
# We'll show the most commonly used methods

demo_list = [1, 2, 3]
print(f"Demo list: {demo_list}")

# Adding elements
demo_list.append(4)  # Add to end
demo_list.insert(0, 0)  # Insert at beginning
demo_list.extend([5, 6])  # Add multiple elements
print(f"After adding: {demo_list}")

# Removing elements
demo_list.remove(0)  # Remove first occurrence
popped = demo_list.pop()  # Remove and return last
print(f"After removing: {demo_list}")
print(f"Popped element: {popped}")

# Other operations
print(f"Length: {len(demo_list)}")
print(f"Index of 2: {demo_list.index(2)}")
print(f"Count of 2: {demo_list.count(2)}")

# INNER LAYER: Understanding method categories
# Adding: append(), insert(), extend()
# Removing: remove(), pop(), clear()
# Searching: index(), count()
# Modifying: sort(), reverse()
# Information: len(), in operator

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. List creation: [item1, item2, item3]")
print("2. List methods: append(), insert(), remove(), pop()")
print("3. List slicing: [start:end:step]")
print("4. List comprehensions: [expr for item in iterable]")
print("5. List sorting: sort(), reverse()")
print("6. List searching: index(), count()")
print("7. Mixed data types in lists")
print("8. List mutability and modification")
print("9. Zero-based indexing")
print("="*50)
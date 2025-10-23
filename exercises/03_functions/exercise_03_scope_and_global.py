"""
Exercise 3: Variable Scope and Global Variables
===============================================

Task:
Understand local and global variable scope in functions.

Requirements:
1. Create a function that uses local variables
2. Create a function that modifies a global variable
3. Create a function that demonstrates the global keyword
4. Create a function that shows variable shadowing
5. Create a function that uses nonlocal for nested functions
6. Demonstrate the difference between local and global scope
7. Show how to access global variables without modifying them

Expected Output:
Local variable in function: 10
Global variable before function: 5
Global variable after function: 15

Using global keyword:
Counter before: 0
Counter after increment: 1
Counter after increment: 2

Variable shadowing:
Global x: 100
Local x in function: 50
Global x after function: 100

Nested function with nonlocal:
Outer function variable: 10
Inner function modified variable: 20
Outer function variable after inner: 20

Accessing global without modification:
Global variable: 42
Local variable: 10
Global variable unchanged: 42
"""

# TODO: Write your solution here
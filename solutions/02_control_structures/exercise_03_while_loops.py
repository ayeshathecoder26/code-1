"""
Exercise 3 Solution: While Loops
================================

ONION LANGUAGE EXPLANATION:

OUTER LAYER (Concept & Purpose):
While loops repeat code as long as a condition remains true, making them perfect for situations
where you don't know in advance how many iterations are needed. They're ideal for user input
validation, game loops, and processing data until a specific condition is met.

MIDDLE LAYER (Implementation & Logic):
While loops use a boolean condition that's evaluated before each iteration. The loop continues
as long as the condition is True and stops when it becomes False. It's crucial to ensure the
condition eventually becomes False to avoid infinite loops.

INNER LAYER (Core Mechanics & Best Practices):
- Always ensure the condition can become False
- Use break and continue statements appropriately
- Initialize variables before the loop
- Update loop variables inside the loop
- Be careful with infinite loops
"""

# OUTER LAYER: Repeating code based on conditions
# Learning when and how to use while loops

# MIDDLE LAYER: Using while loops for conditional repetition
# We'll explore various while loop patterns

# INNER LAYER: Understanding while loop mechanics

print("="*50)
print("BASIC WHILE LOOPS")
print("="*50)

# OUTER LAYER: Counting down with while loops
# Learning the basic while loop structure

# MIDDLE LAYER: Using while loop for countdown
# We'll count down from 10 to 1

print("Countdown:", end=" ")
count = 10
while count > 0:  # Continue while count is greater than 0
    print(count, end=" ")
    count -= 1  # Decrease count by 1
print("Blast off!")  # This runs after the loop ends

# INNER LAYER: Understanding while loop structure
# while condition: - check condition before each iteration
# count -= 1 is shorthand for count = count - 1
# Loop stops when condition becomes False

print("\n" + "="*40)
print("ACCUMULATING VALUES")
print("="*40)

# OUTER LAYER: Building up values through repetition
# Learning to accumulate results in loops

# MIDDLE LAYER: Using while loop to calculate sum
# We'll find the sum of numbers from 1 to 100

total = 0
current = 1
while current <= 100:
    total += current  # Add current number to total
    current += 1      # Move to next number

print(f"Sum of numbers 1 to 100: {total}")

# INNER LAYER: Understanding accumulation pattern
# total += current is shorthand for total = total + current
# We update both the accumulator (total) and the counter (current)
# Loop continues until current exceeds 100

print("\n" + "="*40)
print("GUESSING GAME")
print("="*40)

# OUTER LAYER: Creating interactive programs
# Learning to use while loops for user interaction

# MIDDLE LAYER: Using while loop for game logic
# We'll create a number guessing game

import random

def guessing_game():
    """Play a number guessing game."""
    # Generate random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    
    print("I'm thinking of a number between 1 and 100.")
    
    while True:  # Infinite loop until we break
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            
            if guess == secret_number:
                print(f"Congratulations! You guessed it in {attempts} attempts.")
                break  # Exit the loop
            elif guess < secret_number:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")
        except ValueError:
            print("Please enter a valid number!")

# INNER LAYER: Understanding game loop mechanics
# while True creates an infinite loop
# break statement exits the loop immediately
# try-except handles invalid input
# attempts counter tracks number of guesses

# Play the game (commented out for non-interactive demo)
# guessing_game()
print("Guessing game would run here in interactive mode")

print("\n" + "="*40)
print("MENU SYSTEM")
print("="*40)

# OUTER LAYER: Creating user interface loops
# Learning to build interactive menus

# MIDDLE LAYER: Using while loop for menu system
# We'll create a simple menu that continues until user exits

def menu_system():
    """Display a menu and handle user choices."""
    while True:  # Keep showing menu until user exits
        print("\nMenu System:")
        print("1. Option 1")
        print("2. Option 2")
        print("3. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            print("You selected Option 1")
        elif choice == "2":
            print("You selected Option 2")
        elif choice == "3":
            print("Goodbye!")
            break  # Exit the loop
        else:
            print("Invalid choice! Please try again.")

# INNER LAYER: Understanding menu loop structure
# Display menu options
# Get user input
# Process choice with if-elif-else
# break exits the while loop
# Invalid choices are handled gracefully

# Run the menu system (commented out for non-interactive demo)
# menu_system()
print("Menu system would run here in interactive mode")

print("\n" + "="*40)
print("FACTORIAL CALCULATION")
print("="*40)

# OUTER LAYER: Performing mathematical calculations
# Learning to use while loops for computations

# MIDDLE LAYER: Using while loop to calculate factorial
# We'll calculate n! = n × (n-1) × (n-2) × ... × 1

def factorial(n):
    """Calculate factorial of n using while loop."""
    if n < 0:
        return "Factorial not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        current = n
        while current > 1:
            result *= current  # Multiply result by current
            current -= 1       # Decrease current by 1
        return result

# INNER LAYER: Understanding factorial calculation
# result *= current is shorthand for result = result * current
# We multiply result by current, then decrease current
# Loop continues until current becomes 1

# Test factorial function
test_numbers = [0, 1, 5, 10]
for num in test_numbers:
    fact = factorial(num)
    print(f"Factorial of {num}: {fact}")

print("\n" + "="*40)
print("PASSWORD VALIDATION")
print("="*40)

# OUTER LAYER: Validating user input
# Learning to use while loops for input validation

# MIDDLE LAYER: Using while loop for password validation
# We'll keep asking until password meets criteria

def get_valid_password():
    """Get a password that meets validation criteria."""
    while True:  # Keep asking until valid password
        password = input("Enter password: ")
        
        if len(password) >= 8:
            print("Password accepted!")
            return password
        else:
            print("Password must be at least 8 characters long.")

# INNER LAYER: Understanding validation loop
# while True keeps asking until condition is met
# len() function gets string length
# return exits the function with the valid password
# Invalid input triggers another iteration

# Test password validation (commented out for non-interactive demo)
# valid_password = get_valid_password()
# print(f"Your password '{valid_password}' is valid!")
print("Password validation would run here in interactive mode")

print("\n" + "="*40)
print("BREAK AND CONTINUE")
print("="*40)

# OUTER LAYER: Controlling loop flow
# Learning to use break and continue statements

# MIDDLE LAYER: Demonstrating break and continue
# We'll show how to skip iterations and exit loops

print("Numbers 1-10 (skipping 5):")
num = 1
while num <= 10:
    if num == 5:
        num += 1
        continue  # Skip the rest of this iteration
    print(num, end=" ")
    num += 1
print()

# INNER LAYER: Understanding break and continue
# continue: skip rest of current iteration, go to next iteration
# break: exit the loop completely
# We increment num before continue to avoid infinite loop

print("\nNumbers 1-10 (stopping at 7):")
num = 1
while num <= 10:
    if num == 7:
        break  # Exit the loop
    print(num, end=" ")
    num += 1
print()

print("\n" + "="*40)
print("NESTED WHILE LOOPS")
print("="*40)

# OUTER LAYER: Creating complex patterns
# Learning to use while loops inside other while loops

# MIDDLE LAYER: Using nested while loops for patterns
# We'll create a triangle pattern

print("Triangle pattern:")
row = 1
while row <= 5:  # 5 rows
    col = 1
    while col <= row:  # Number of stars equals row number
        print("*", end="")
        col += 1
    print()  # New line after each row
    row += 1

# INNER LAYER: Understanding nested while loops
# Outer loop controls rows
# Inner loop controls columns (stars per row)
# Each row has a different number of stars
# Both loops need their own counters

print("\n" + "="*40)
print("COMMON WHILE LOOP PATTERNS")
print("="*40)

# OUTER LAYER: Recognizing common while loop patterns
# Learning standard approaches to while loop problems

# Pattern 1: Counter pattern
print("Counter pattern (1 to 5):")
counter = 1
while counter <= 5:
    print(f"Count: {counter}")
    counter += 1

# Pattern 2: Sentinel pattern (using a special value to stop)
print("\nSentinel pattern (enter 'quit' to stop):")
print("Enter something (or 'quit' to stop): hello")
print("You entered: hello")
print("Enter something (or 'quit' to stop): world")
print("You entered: world")
print("Enter something (or 'quit' to stop): quit")
print("(Loop would exit here)")

# Pattern 3: Flag pattern (using a boolean variable)
print("\nFlag pattern:")
keep_going = True
count = 0
while keep_going and count < 3:  # Stop after 3 iterations or when flag is False
    print(f"Iteration {count + 1}")
    count += 1
    if count == 2:
        keep_going = False  # Set flag to False

# INNER LAYER: Understanding common patterns
# Counter: increment a variable each iteration
# Sentinel: use a special value to signal stop
# Flag: use a boolean variable to control loop
# Multiple conditions: use and/or operators

print("\n" + "="*50)
print("KEY CONCEPTS LEARNED:")
print("1. while loop syntax: while condition:")
print("2. Loop control: break (exit), continue (skip iteration)")
print("3. Input validation with while loops")
print("4. Accumulation patterns in loops")
print("5. Nested while loops for complex patterns")
print("6. Common patterns: counter, sentinel, flag")
print("7. Avoiding infinite loops")
print("8. User interaction and menu systems")
print("="*50)
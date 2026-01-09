# Python Basics - Foundations

## Introduction to Python

Python is a high-level, interpreted programming language known for its simplicity and readability. Created by Guido van Rossum in 1991, it emphasizes code readability and allows programmers to express concepts in fewer lines of code.

### Why Python?
- **Easy to learn**: Clean, readable syntax
- **Versatile**: Web development, data science, automation, AI, and more
- **Large ecosystem**: Extensive standard library and third-party packages
- **Community**: Active, supportive community and abundant resources
- **Career opportunities**: High demand across industries

## Installation and Setup

### Installing Python
```bash
# Check if Python is installed
python --version  # or python3 --version

# Download from python.org or use a package manager
# macOS (using Homebrew)
brew install python3

# Ubuntu/Debian
sudo apt-get install python3 python3-pip

# Windows: Download from python.org
```

### Setting Up a Development Environment
```bash
# Create a virtual environment
python -m venv myenv

# Activate it
# Windows
myenv\\Scripts\\activate

# macOS/Linux
source myenv/bin/activate

# Install packages
pip install package_name
```

## Python Syntax Basics

### Comments
```python
# This is a single-line comment

"""
This is a multi-line comment
or docstring when used in specific contexts
"""
```

### Variables and Data Types

#### Variables
```python
# Variables don't need type declaration
name = "Alice"        # String
age = 30              # Integer
height = 5.6          # Float
is_student = True     # Boolean

# Multiple assignment
x, y, z = 1, 2, 3
a = b = c = 0
```

#### Basic Data Types

**Integers**
```python
x = 10
y = -5
big_number = 1_000_000  # Underscores for readability
```

**Floats**
```python
pi = 3.14159
scientific = 1.5e-3  # Scientific notation: 0.0015
```

**Strings**
```python
single = 'Hello'
double = "World"
multi_line = """This is a
multi-line string"""

# String operations
name = "Python"
print(name[0])        # P (indexing)
print(name[0:3])      # Pyt (slicing)
print(name.upper())   # PYTHON
print(name.lower())   # python
print(len(name))      # 6

# String formatting
age = 25
print(f"I am {age} years old")           # f-strings (Python 3.6+)
print("I am {} years old".format(age))   # .format()
print("I am %d years old" % age)         # % operator (old style)
```

**Booleans**
```python
is_valid = True
is_empty = False

# Boolean operations
print(True and False)   # False
print(True or False)    # True
print(not True)         # False
```

**None Type**
```python
value = None  # Represents absence of value
```

### Type Conversion
```python
# Convert between types
x = int("10")         # String to int
y = float("3.14")     # String to float
z = str(42)           # Int to string
b = bool(1)           # Int to bool (0 is False, everything else is True)
```

## Operators

### Arithmetic Operators
```python
# Basic arithmetic
a = 10 + 5      # Addition: 15
b = 10 - 5      # Subtraction: 5
c = 10 * 5      # Multiplication: 50
d = 10 / 5      # Division: 2.0 (always returns float)
e = 10 // 3     # Floor division: 3
f = 10 % 3      # Modulus (remainder): 1
g = 2 ** 3      # Exponentiation: 8
```

### Comparison Operators
```python
x = 10
y = 5

x == y    # Equal to: False
x != y    # Not equal: True
x > y     # Greater than: True
x < y     # Less than: False
x >= y    # Greater than or equal: True
x <= y    # Less than or equal: False
```

### Logical Operators
```python
x = True
y = False

x and y   # Logical AND: False
x or y    # Logical OR: True
not x     # Logical NOT: False
```

### Assignment Operators
```python
x = 10
x += 5    # x = x + 5  → 15
x -= 3    # x = x - 3  → 12
x *= 2    # x = x * 2  → 24
x /= 4    # x = x / 4  → 6.0
```

## Control Flow

### If-Elif-Else Statements
```python
age = 18

if age < 18:
    print("Minor")
elif age == 18:
    print("Just turned 18!")
else:
    print("Adult")

# Ternary operator (one-liner)
status = "Adult" if age >= 18 else "Minor"
```

### Loops

#### For Loop
```python
# Loop through a range
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Loop with index
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Loop through a string
for char in "Python":
    print(char)
```

#### While Loop
```python
count = 0
while count < 5:
    print(count)
    count += 1

# While with break
while True:
    response = input("Continue? (y/n): ")
    if response.lower() == 'n':
        break

# While with continue
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue  # Skip when i is 3
    print(i)
```

### Break and Continue
```python
# Break: Exit the loop entirely
for i in range(10):
    if i == 5:
        break
    print(i)  # Prints 0-4

# Continue: Skip current iteration
for i in range(5):
    if i == 2:
        continue
    print(i)  # Prints 0, 1, 3, 4
```

## Basic Data Structures

### Lists
```python
# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "two", 3.0, True]

# Accessing elements
print(fruits[0])     # First element: apple
print(fruits[-1])    # Last element: cherry
print(fruits[0:2])   # Slicing: ['apple', 'banana']

# Modifying lists
fruits.append("orange")           # Add to end
fruits.insert(1, "mango")         # Insert at position
fruits.remove("banana")           # Remove by value
popped = fruits.pop()             # Remove and return last item
fruits[0] = "pear"                # Change element

# List operations
len(fruits)                       # Length
"apple" in fruits                 # Membership test
fruits.sort()                     # Sort in place
sorted_fruits = sorted(fruits)    # Return sorted copy
fruits.reverse()                  # Reverse in place
```

### Tuples
```python
# Immutable sequences
coordinates = (10, 20)
single_item = (42,)  # Comma required for single item

# Accessing
x, y = coordinates  # Unpacking
print(coordinates[0])

# Tuples are immutable
# coordinates[0] = 15  # This would raise an error
```

### Dictionaries
```python
# Key-value pairs
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Accessing
print(person["name"])              # Alice
print(person.get("age"))           # 30
print(person.get("job", "N/A"))    # N/A (default if key not found)

# Modifying
person["age"] = 31                 # Update
person["job"] = "Engineer"         # Add new key
del person["city"]                 # Delete key

# Dictionary operations
person.keys()                      # Get all keys
person.values()                    # Get all values
person.items()                     # Get key-value pairs

# Looping through dictionary
for key, value in person.items():
    print(f"{key}: {value}")
```

### Sets
```python
# Unordered collection of unique elements
fruits = {"apple", "banana", "cherry"}
numbers = {1, 2, 3, 3, 4}  # Duplicates automatically removed

# Set operations
fruits.add("orange")
fruits.remove("banana")
"apple" in fruits  # Membership test

# Set mathematics
set1 = {1, 2, 3}
set2 = {3, 4, 5}
set1 | set2  # Union: {1, 2, 3, 4, 5}
set1 & set2  # Intersection: {3}
set1 - set2  # Difference: {1, 2}
```

## Functions

### Basic Functions
```python
def greet(name):
    """Function to greet a person."""
    return f"Hello, {name}!"

# Calling the function
message = greet("Alice")
print(message)  # Hello, Alice!
```

### Function Parameters
```python
# Default parameters
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# Keyword arguments
print(greet("Alice"))                    # Hello, Alice!
print(greet("Bob", greeting="Hi"))       # Hi, Bob!

# Variable number of arguments
def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3, 4))  # 10

# Keyword arguments dictionary
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="NYC")
```

### Lambda Functions
```python
# Anonymous functions
square = lambda x: x ** 2
add = lambda x, y: x + y

print(square(5))     # 25
print(add(3, 4))     # 7

# Often used with map, filter
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

## Input and Output

### User Input
```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))  # Convert to int

print(f"Hello {name}, you are {age} years old")
```

### Print Function
```python
# Basic printing
print("Hello, World!")

# Multiple values
print("Name:", name, "Age:", age)

# Custom separator and end
print("A", "B", "C", sep="-")  # A-B-C
print("Hello", end=" ")
print("World")  # Hello World (no newline between)

# Formatted printing
name = "Alice"
age = 30
print(f"Name: {name}, Age: {age}")  # f-string (recommended)
```

## Error Handling Basics

### Try-Except
```python
try:
    number = int(input("Enter a number: "))
    result = 10 / number
    print(f"Result: {result}")
except ValueError:
    print("Invalid input! Please enter a number.")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print("Operation successful!")  # Runs if no exception
finally:
    print("Cleanup code")  # Always runs
```

## File Handling Basics

### Reading Files
```python
# Method 1: Using 'with' (recommended)
with open("file.txt", "r") as file:
    content = file.read()
    print(content)

# Method 2: Reading line by line
with open("file.txt", "r") as file:
    for line in file:
        print(line.strip())

# Method 3: Read all lines into a list
with open("file.txt", "r") as file:
    lines = file.readlines()
```

### Writing Files
```python
# Write mode (overwrites file)
with open("output.txt", "w") as file:
    file.write("Hello, World!\\n")
    file.write("Second line\\n")

# Append mode
with open("output.txt", "a") as file:
    file.write("Appended line\\n")

# Writing a list
lines = ["Line 1\\n", "Line 2\\n", "Line 3\\n"]
with open("output.txt", "w") as file:
    file.writelines(lines)
```

## Modules and Imports

### Importing Modules
```python
# Import entire module
import math
print(math.pi)
print(math.sqrt(16))

# Import specific functions
from math import pi, sqrt
print(pi)
print(sqrt(16))

# Import with alias
import math as m
print(m.pi)

# Import all (not recommended)
from math import *
```

### Common Standard Library Modules
```python
import random
print(random.randint(1, 10))      # Random integer

import datetime
print(datetime.datetime.now())    # Current date/time

import os
print(os.getcwd())                # Current directory

import json
data = json.dumps({"key": "value"})  # Convert to JSON

import sys
print(sys.version)                # Python version
```

## Best Practices for Beginners

### 1. Naming Conventions
```python
# Variables and functions: lowercase with underscores
user_name = "Alice"
def calculate_total():
    pass

# Constants: uppercase with underscores
MAX_SIZE = 100
PI = 3.14159

# Classes: PascalCase (covered in OOP)
class MyClass:
    pass
```

### 2. Code Readability
```python
# Use meaningful names
# Bad
x = 10
# Good
student_count = 10

# Use whitespace
# Bad
if x>5:y=x*2
# Good
if x > 5:
    y = x * 2

# Add comments for complex logic
# Calculate compound interest
principal = 1000
rate = 0.05
time = 2
amount = principal * (1 + rate) ** time
```

### 3. Common Mistakes to Avoid
```python
# Mistake 1: Comparing with ==  instead of 'is' for None
# Bad
if x == None:
# Good
if x is None:

# Mistake 2: Mutable default arguments (covered in advanced)
# Bad
def add_item(item, items=[]):
    items.append(item)
    return items

# Mistake 3: Not using context managers for files
# Bad
file = open("file.txt")
content = file.read()
file.close()  # Might not execute if error occurs

# Good
with open("file.txt") as file:
    content = file.read()
```

## Practice Exercises

### Exercise 1: Temperature Converter
```python
# Write a program that converts Celsius to Fahrenheit
# Formula: F = C * 9/5 + 32

celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = celsius * 9/5 + 32
print(f"{celsius}°C is {fahrenheit}°F")
```

### Exercise 2: Simple Calculator
```python
# Create a calculator that performs basic operations
def calculator():
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            return "Error: Division by zero"
    else:
        return "Invalid operator"

    return f"Result: {result}"

print(calculator())
```

### Exercise 3: Word Counter
```python
# Count word frequency in a text
text = "hello world hello python world"
words = text.split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)
```

## Next Steps

Once comfortable with these basics, move on to:
- Object-Oriented Programming (OOP)
- Advanced data structures
- File handling and data persistence
- Working with external libraries
- Building complete projects

Remember: **Practice is key!** Write code every day, even if just for 15 minutes.

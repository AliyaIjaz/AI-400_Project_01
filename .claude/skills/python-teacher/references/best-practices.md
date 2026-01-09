# Python Best Practices and Idioms

## Code Style (PEP 8)

PEP 8 is the style guide for Python code. Following it makes your code more readable and consistent with the broader Python community.

### Naming Conventions

```python
# Variables and functions: lowercase with underscores (snake_case)
user_name = "Alice"
total_count = 100

def calculate_total_price():
    pass

# Constants: uppercase with underscores
MAX_CONNECTIONS = 100
DEFAULT_TIMEOUT = 30
PI = 3.14159

# Classes: PascalCase (CapWords)
class UserProfile:
    pass

class ShoppingCart:
    pass

# Private attributes: leading underscore
class MyClass:
    def __init__(self):
        self._internal_value = 42  # "Protected"
        self.__private_value = 99  # "Private"

# Module names: lowercase, short, no underscores if possible
# my_module.py or mymodule.py
```

### Indentation and Whitespace

```python
# Use 4 spaces per indentation level (not tabs)
def my_function():
    if True:
        print("Properly indented")

# Blank lines
# - 2 blank lines around top-level functions and classes
# - 1 blank line around methods inside a class

class MyClass:
    def __init__(self):
        pass

    def method_one(self):
        pass


def standalone_function():
    pass


# Whitespace in expressions
# Good
spam(ham[1], {eggs: 2})
x = 1
if x == 4:
    print(x, y)

# Bad
spam( ham[ 1 ], { eggs: 2 } )
x=1
if x == 4 :
    print( x , y )
```

### Line Length

```python
# Keep lines under 79 characters (72 for docstrings/comments)

# Good: Break long lines
result = some_function(
    argument_one, argument_two,
    argument_three, argument_four
)

# Long strings
long_message = (
    "This is a very long string that "
    "spans multiple lines and is easier "
    "to read this way"
)

# Long condition
if (condition_one and condition_two
        and condition_three):
    do_something()
```

## Pythonic Code

### Use List Comprehensions

```python
# Instead of this:
squares = []
for x in range(10):
    squares.append(x**2)

# Write this:
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(20) if x % 2 == 0]

# Dictionary comprehension
square_dict = {x: x**2 for x in range(5)}

# Set comprehension
unique_lengths = {len(word) for word in ['hello', 'world', 'hi']}
```

### Enumerate Instead of Range(len())

```python
fruits = ['apple', 'banana', 'cherry']

# Bad
for i in range(len(fruits)):
    print(i, fruits[i])

# Good
for i, fruit in enumerate(fruits):
    print(i, fruit)

# Starting from different index
for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)
```

### Use zip() for Parallel Iteration

```python
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]

# Bad
for i in range(len(names)):
    print(f"{names[i]} is {ages[i]} years old")

# Good
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# Multiple iterables
for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age}, {city}")
```

### Use with for File Operations

```python
# Bad - file might not close if error occurs
file = open('data.txt')
data = file.read()
file.close()

# Good - file automatically closes
with open('data.txt') as file:
    data = file.read()

# Multiple context managers
with open('input.txt') as infile, open('output.txt', 'w') as outfile:
    outfile.write(infile.read())
```

### Use get() for Dictionaries

```python
person = {'name': 'Alice', 'age': 30}

# Bad - raises KeyError if key doesn't exist
# city = person['city']

# Good - returns None or default value
city = person.get('city')
city = person.get('city', 'Unknown')

# Use setdefault for initialization
person.setdefault('country', 'USA')
```

### Truth Value Testing

```python
# Bad
if len(my_list) == 0:
    print("Empty")

if my_string == "":
    print("Empty string")

# Good - empty sequences/strings are falsy
if not my_list:
    print("Empty")

if not my_string:
    print("Empty string")

# Objects that are falsy:
# - None
# - False
# - 0, 0.0, 0j
# - '', (), [], {}
# - Empty custom objects with __bool__ or __len__ returning False/0
```

### Use is for None Comparison

```python
value = None

# Bad
if value == None:
    pass

# Good
if value is None:
    pass

# Also for True/False (though usually not needed)
if flag is True:
    pass

# But often you can just do:
if flag:
    pass
```

### String Concatenation

```python
name = "Alice"
age = 30

# Bad - slow for multiple concatenations
message = "Hello, " + name + "! You are " + str(age) + " years old."

# Good - use f-strings (Python 3.6+)
message = f"Hello, {name}! You are {age} years old."

# For complex formatting
value = 1234.5678
formatted = f"{value:.2f}"  # "1234.57"

# Join for multiple strings
words = ['Hello', 'world', 'from', 'Python']
sentence = ' '.join(words)
```

### Use any() and all()

```python
numbers = [1, 2, 3, 4, 5]

# Bad
has_even = False
for num in numbers:
    if num % 2 == 0:
        has_even = True
        break

# Good
has_even = any(num % 2 == 0 for num in numbers)

# Check if all elements meet condition
all_positive = all(num > 0 for num in numbers)
```

## Error Handling

### Specific Exception Handling

```python
# Bad - catches everything
try:
    result = risky_operation()
except:
    print("Something went wrong")

# Good - specific exceptions
try:
    result = int(user_input)
except ValueError:
    print("Please enter a valid number")
except TypeError:
    print("Invalid input type")

# Multiple exceptions
try:
    result = process_data()
except (ValueError, TypeError) as e:
    print(f"Error: {e}")
```

### Use else and finally

```python
try:
    file = open('data.txt')
    data = file.read()
except FileNotFoundError:
    print("File not found")
else:
    # Runs if no exception occurred
    print("File read successfully")
finally:
    # Always runs
    file.close() if 'file' in locals() else None
```

### Custom Exceptions

```python
class ValidationError(Exception):
    """Raised when validation fails"""
    pass

class InsufficientFundsError(Exception):
    """Raised when account has insufficient funds"""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        message = f"Insufficient funds: {balance} < {amount}"
        super().__init__(message)

# Usage
def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount
```

### EAFP vs LBYL

```python
# LBYL (Look Before You Leap) - Check first
if key in my_dict:
    value = my_dict[key]
else:
    value = default_value

# EAFP (Easier to Ask for Forgiveness than Permission) - Try and catch
try:
    value = my_dict[key]
except KeyError:
    value = default_value

# Python prefers EAFP - it's faster when exceptions are rare
```

## Code Organization

### Module Structure

```python
"""
Module docstring explaining what this module does.

This should be at the top of every module.
"""

# Standard library imports
import os
import sys
from datetime import datetime

# Third-party imports
import requests
import numpy as np

# Local application imports
from myapp.models import User
from myapp.utils import helper_function

# Constants
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30

# Classes
class MyClass:
    pass

# Functions
def my_function():
    pass

# Main execution
if __name__ == "__main__":
    # Code to run when script is executed directly
    main()
```

### Function Design

```python
def calculate_discount(price, discount_percent, customer_type='regular'):
    """
    Calculate discounted price.

    Args:
        price (float): Original price
        discount_percent (float): Discount percentage (0-100)
        customer_type (str): Type of customer ('regular', 'premium')

    Returns:
        float: Discounted price

    Raises:
        ValueError: If discount_percent is not in valid range

    Example:
        >>> calculate_discount(100, 10)
        90.0
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")

    discount = price * (discount_percent / 100)

    if customer_type == 'premium':
        discount *= 1.5  # Extra discount for premium customers

    return price - discount
```

## Performance Tips

### Use Built-in Functions

```python
import time

numbers = list(range(1000000))

# Slow
start = time.time()
result = 0
for num in numbers:
    result += num
print(f"Loop: {time.time() - start:.4f}s")

# Fast - built-in C implementation
start = time.time()
result = sum(numbers)
print(f"Built-in: {time.time() - start:.4f}s")
```

### Use Local Variables

```python
# Slow - global lookup
def process_data():
    for i in range(1000):
        result = len([1, 2, 3])  # len lookup each iteration

# Fast - local variable
def process_data():
    length_func = len  # Cache the function
    for i in range(1000):
        result = length_func([1, 2, 3])
```

### Use Generators for Large Datasets

```python
# Memory inefficient - loads everything into memory
def get_numbers():
    return [x for x in range(1000000)]

# Memory efficient - generates values on demand
def get_numbers():
    return (x for x in range(1000000))

# Even better - use yield
def get_numbers():
    for x in range(1000000):
        yield x

# Usage
for num in get_numbers():
    if num > 10:
        break  # Can stop early without processing everything
```

### Use collections Module

```python
from collections import defaultdict, Counter, namedtuple, deque

# defaultdict - no need to check if key exists
word_count = defaultdict(int)
for word in words:
    word_count[word] += 1

# Counter - count hashable objects
counts = Counter(['a', 'b', 'c', 'a', 'b', 'a'])
print(counts.most_common(2))  # [('a', 3), ('b', 2)]

# namedtuple - lightweight object
Point = namedtuple('Point', ['x', 'y'])
p = Point(10, 20)
print(p.x, p.y)

# deque - efficient appends/pops from both ends
queue = deque([1, 2, 3])
queue.appendleft(0)
queue.pop()
```

## Testing Best Practices

### Write Testable Code

```python
# Bad - hard to test
def process_and_save():
    data = download_data()
    result = process(data)
    save_to_database(result)

# Good - easy to test each part
def download_data():
    # Download logic
    pass

def process(data):
    # Processing logic
    return processed_data

def save_to_database(data):
    # Save logic
    pass

def process_and_save():
    data = download_data()
    result = process(data)
    save_to_database(result)
```

### Use Type Hints

```python
from typing import List, Dict, Optional, Union

def greet(name: str) -> str:
    return f"Hello, {name}!"

def process_users(users: List[Dict[str, str]]) -> List[str]:
    return [user['name'] for user in users]

def find_user(user_id: int) -> Optional[Dict]:
    # May return None
    return user_dict if found else None

def flexible_input(value: Union[int, str]) -> str:
    # Accepts int or str
    return str(value)
```

## Security Best Practices

### Never Use eval() on User Input

```python
# DANGEROUS - allows arbitrary code execution
user_input = input("Enter calculation: ")
result = eval(user_input)  # User could enter: __import__('os').system('rm -rf /')

# Safe alternatives
import ast
result = ast.literal_eval(user_input)  # Only allows literals
```

### SQL Injection Prevention

```python
# Bad - vulnerable to SQL injection
query = f"SELECT * FROM users WHERE username = '{username}'"

# Good - use parameterized queries
cursor.execute(
    "SELECT * FROM users WHERE username = ?",
    (username,)
)
```

### Secure Password Handling

```python
import hashlib
import secrets

# Never store plain text passwords
def hash_password(password: str) -> str:
    # Add salt
    salt = secrets.token_hex(16)
    # Hash with salt
    hashed = hashlib.pbkdf2_hmac('sha256',
                                  password.encode(),
                                  salt.encode(),
                                  100000)
    return f"{salt}${hashed.hex()}"

# Use libraries like bcrypt in production
import bcrypt
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
```

## Documentation

### Docstrings

```python
def complex_function(arg1, arg2, option=None):
    """
    One-line summary of function.

    More detailed description of what the function does,
    including any important implementation details.

    Args:
        arg1 (int): Description of arg1
        arg2 (str): Description of arg2
        option (bool, optional): Description of option.
            Defaults to None.

    Returns:
        tuple: Description of return value
            (value1, value2) where value1 is...

    Raises:
        ValueError: When arg1 is negative
        TypeError: When arg2 is not a string

    Example:
        >>> complex_function(42, "test")
        (84, "test_processed")

    Note:
        Any additional notes about the function

    See Also:
        related_function: Related functionality
    """
    pass
```

## Common Anti-Patterns to Avoid

### 1. Mutable Default Arguments

```python
# Bad
def append_to_list(item, my_list=[]):
    my_list.append(item)
    return my_list

# Good
def append_to_list(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list
```

### 2. Catching Too Broad Exceptions

```python
# Bad
try:
    risky_operation()
except Exception:
    pass  # Silently fails

# Good
try:
    risky_operation()
except ValueError as e:
    logging.error(f"Value error: {e}")
    raise
```

### 3. Using * Imports

```python
# Bad - pollutes namespace
from module import *

# Good - explicit
from module import specific_function, SpecificClass
```

## Code Review Checklist

- [ ] Follows PEP 8 style guide
- [ ] Meaningful variable and function names
- [ ] Appropriate comments and docstrings
- [ ] Error handling is specific and appropriate
- [ ] No hardcoded values (use constants)
- [ ] Functions do one thing (Single Responsibility)
- [ ] Code is DRY (Don't Repeat Yourself)
- [ ] Tests are included
- [ ] Type hints where appropriate
- [ ] Security considerations addressed

## Summary

Writing Pythonic code means:
- **Readability**: Code should be easy to understand
- **Simplicity**: Use the simplest solution that works
- **Consistency**: Follow conventions
- **Explicitness**: Be clear about intent
- **Practicality**: Favor pragmatism over purity

Remember: "Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex." - The Zen of Python

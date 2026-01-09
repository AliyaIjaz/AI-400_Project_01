"""
Beginner Python Examples
Collection of common patterns and examples for beginners
"""

# ============================================================================
# EXAMPLE 1: Hello World and Basic Output
# ============================================================================

def hello_world():
    """The traditional first program"""
    print("Hello, World!")
    print("Welcome to Python!")


# ============================================================================
# EXAMPLE 2: Variables and Data Types
# ============================================================================

def variables_demo():
    """Demonstrate different variable types"""
    # Numbers
    age = 25
    height = 5.9
    complex_num = 3 + 4j

    # Strings
    name = "Alice"
    message = f"Hello, my name is {name} and I am {age} years old."

    # Booleans
    is_student = True
    has_graduated = False

    # None
    unknown = None

    print(f"Age: {age}, Height: {height}")
    print(message)
    print(f"Is student: {is_student}")


# ============================================================================
# EXAMPLE 3: User Input
# ============================================================================

def user_input_example():
    """Get input from user and process it"""
    name = input("What is your name? ")
    age = int(input("What is your age? "))

    print(f"Hello {name}! In 10 years, you will be {age + 10} years old.")


# ============================================================================
# EXAMPLE 4: If-Else Statements
# ============================================================================

def check_age(age):
    """Categorize person by age"""
    if age < 13:
        return "Child"
    elif age < 20:
        return "Teenager"
    elif age < 65:
        return "Adult"
    else:
        return "Senior"


def grade_calculator(score):
    """Calculate letter grade from numeric score"""
    if score >= 90:
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    elif score >= 70:
        grade = 'C'
    elif score >= 60:
        grade = 'D'
    else:
        grade = 'F'

    return grade


# ============================================================================
# EXAMPLE 5: Loops
# ============================================================================

def for_loop_examples():
    """Various for loop patterns"""
    # Simple range
    print("Counting to 5:")
    for i in range(5):
        print(i, end=" ")
    print()

    # Range with start and stop
    print("\\nEven numbers from 0 to 10:")
    for i in range(0, 11, 2):
        print(i, end=" ")
    print()

    # Loop through list
    fruits = ["apple", "banana", "cherry"]
    print("\\nFruits:")
    for fruit in fruits:
        print(f"- {fruit}")

    # Loop with enumerate
    print("\\nFruits with index:")
    for index, fruit in enumerate(fruits, 1):
        print(f"{index}. {fruit}")


def while_loop_examples():
    """While loop patterns"""
    # Count to 5
    count = 0
    while count < 5:
        print(count, end=" ")
        count += 1
    print()

    # Sum until threshold
    total = 0
    num = 1
    while total < 100:
        total += num
        num += 1
    print(f"Sum reached 100 at number {num-1}")


# ============================================================================
# EXAMPLE 6: Functions
# ============================================================================

def greet(name, greeting="Hello"):
    """Greet someone with a customizable greeting"""
    return f"{greeting}, {name}!"


def calculate_rectangle_area(length, width):
    """Calculate area of a rectangle"""
    return length * width


def calculate_circle_area(radius):
    """Calculate area of a circle"""
    pi = 3.14159
    return pi * radius ** 2


def sum_numbers(*args):
    """Sum any number of arguments"""
    return sum(args)


# ============================================================================
# EXAMPLE 7: Lists
# ============================================================================

def list_operations():
    """Demonstrate common list operations"""
    # Create list
    numbers = [1, 2, 3, 4, 5]

    # Add elements
    numbers.append(6)           # Add to end
    numbers.insert(0, 0)        # Insert at position
    numbers.extend([7, 8])      # Add multiple items

    # Access elements
    first = numbers[0]
    last = numbers[-1]
    middle = numbers[2:5]       # Slicing

    # Modify
    numbers[0] = 10

    # Remove
    numbers.remove(10)          # Remove by value
    popped = numbers.pop()      # Remove and return last

    # Search
    if 3 in numbers:
        index = numbers.index(3)

    # Sort
    numbers.sort()              # In-place
    sorted_nums = sorted(numbers)  # Returns new list

    return numbers


# ============================================================================
# EXAMPLE 8: Dictionaries
# ============================================================================

def dictionary_operations():
    """Demonstrate dictionary operations"""
    # Create dictionary
    student = {
        "name": "Alice",
        "age": 20,
        "major": "Computer Science"
    }

    # Access
    name = student["name"]
    age = student.get("age")
    grade = student.get("grade", "N/A")  # Default value

    # Modify
    student["age"] = 21
    student["grade"] = "A"

    # Delete
    del student["major"]

    # Loop through dictionary
    for key, value in student.items():
        print(f"{key}: {value}")

    return student


# ============================================================================
# EXAMPLE 9: File Operations
# ============================================================================

def write_file_example(filename="example.txt"):
    """Write data to a file"""
    lines = [
        "Line 1: Hello\\n",
        "Line 2: World\\n",
        "Line 3: Python\\n"
    ]

    with open(filename, 'w') as file:
        file.writelines(lines)

    print(f"Wrote {len(lines)} lines to {filename}")


def read_file_example(filename="example.txt"):
    """Read data from a file"""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print("File contents:")
            print(content)
    except FileNotFoundError:
        print(f"File {filename} not found!")


# ============================================================================
# EXAMPLE 10: String Manipulation
# ============================================================================

def string_operations():
    """Common string operations"""
    text = "  Hello, World!  "

    # Case conversion
    upper = text.upper()
    lower = text.lower()
    title = text.title()

    # Strip whitespace
    stripped = text.strip()

    # Split and join
    words = stripped.split(", ")
    joined = "-".join(words)

    # Replace
    replaced = text.replace("World", "Python")

    # Check content
    starts_with = text.strip().startswith("Hello")
    ends_with = text.strip().endswith("!")
    contains = "World" in text

    # String formatting
    name = "Alice"
    age = 25
    formatted = f"Name: {name}, Age: {age}"

    return {
        "original": text,
        "upper": upper,
        "words": words,
        "formatted": formatted
    }


# ============================================================================
# EXAMPLE 11: List Comprehensions
# ============================================================================

def list_comprehension_examples():
    """Demonstrate list comprehensions"""
    # Basic list comprehension
    squares = [x**2 for x in range(10)]

    # With condition
    evens = [x for x in range(20) if x % 2 == 0]

    # Transform strings
    words = ["hello", "world", "python"]
    upper_words = [word.upper() for word in words]

    # Nested comprehension
    matrix = [[i*j for j in range(3)] for i in range(3)]

    return {
        "squares": squares,
        "evens": evens,
        "upper": upper_words,
        "matrix": matrix
    }


# ============================================================================
# EXAMPLE 12: Error Handling
# ============================================================================

def safe_division(a, b):
    """Safely divide two numbers with error handling"""
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None
    except TypeError:
        print("Error: Invalid input types!")
        return None


def safe_input():
    """Get number input with error handling"""
    while True:
        try:
            value = int(input("Enter a number: "))
            return value
        except ValueError:
            print("Invalid input! Please enter a number.")


# ============================================================================
# EXAMPLE 13: Simple Class
# ============================================================================

class Person:
    """Simple Person class"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name}"

    def birthday(self):
        self.age += 1
        return f"Happy birthday! Now {self.age} years old"


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Beginner Examples")
    print("=" * 50)

    # Run some examples
    hello_world()
    print("\\n" + "=" * 50)

    print("\\nList Comprehensions:")
    results = list_comprehension_examples()
    print(f"Squares: {results['squares'][:5]}...")
    print(f"Evens: {results['evens'][:5]}...")

    print("\\n" + "=" * 50)
    print("\\nString Operations:")
    string_results = string_operations()
    print(f"Formatted: {string_results['formatted']}")

    print("\\n" + "=" * 50)
    print("\\nPerson Class:")
    person = Person("Alice", 25)
    print(person.greet())
    print(person.birthday())

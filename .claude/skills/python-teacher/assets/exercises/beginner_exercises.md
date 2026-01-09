# Beginner Python Exercises

Complete these exercises to practice Python fundamentals. Solutions are provided at the end.

## Level 1: Variables and Basic Operations

### Exercise 1.1: Personal Info
Write a program that asks for the user's name and age, then prints:
- Their name in uppercase
- How many years until they turn 100
- Their name repeated as many times as their age

**Hint**: Use `input()`, `int()`, and string multiplication.

### Exercise 1.2: Temperature Converter
Create a program that converts Celsius to Fahrenheit.
- Formula: F = C × 9/5 + 32
- Test with: 0°C, 100°C, 37°C

### Exercise 1.3: Simple Calculator
Write a calculator that:
- Takes two numbers as input
- Asks for an operation (+, -, *, /)
- Performs the operation and displays the result

## Level 2: Control Flow

### Exercise 2.1: Odd or Even
Write a function that checks if a number is odd or even.
```python
def is_even(number):
    # Your code here
    pass

# Test
print(is_even(4))   # True
print(is_even(7))   # False
```

### Exercise 2.2: Grade Classifier
Create a function that takes a score (0-100) and returns the letter grade:
- A: 90-100
- B: 80-89
- C: 70-79
- D: 60-69
- F: Below 60

### Exercise 2.3: Leap Year Checker
Write a function to check if a year is a leap year.
Rules:
- Divisible by 4: leap year
- Except if divisible by 100: not a leap year
- Except if divisible by 400: leap year

```python
def is_leap_year(year):
    # Your code here
    pass

# Test
print(is_leap_year(2000))  # True
print(is_leap_year(1900))  # False
print(is_leap_year(2024))  # True
```

## Level 3: Lists and Loops

### Exercise 3.1: Sum and Average
Write functions to calculate the sum and average of a list of numbers.
```python
def calculate_sum(numbers):
    # Your code here
    pass

def calculate_average(numbers):
    # Your code here
    pass

# Test
nums = [10, 20, 30, 40, 50]
print(calculate_sum(nums))      # 150
print(calculate_average(nums))  # 30.0
```

### Exercise 3.2: Find Maximum
Write a function that finds the maximum number in a list WITHOUT using the built-in `max()` function.

### Exercise 3.3: Reverse a List
Create a function that reverses a list WITHOUT using the built-in `reverse()` method or slicing.

### Exercise 3.4: FizzBuzz
Write a program that prints numbers from 1 to 100, but:
- For multiples of 3, print "Fizz"
- For multiples of 5, print "Buzz"
- For multiples of both 3 and 5, print "FizzBuzz"

## Level 4: Strings

### Exercise 4.1: Palindrome Checker
Write a function that checks if a string is a palindrome (reads the same forwards and backwards).
```python
def is_palindrome(text):
    # Your code here
    pass

# Test
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
print(is_palindrome("A man a plan a canal Panama"))  # True (ignore spaces and case)
```

### Exercise 4.2: Count Vowels
Create a function that counts the number of vowels in a string.

### Exercise 4.3: Word Counter
Write a function that counts how many times each word appears in a text.
```python
def count_words(text):
    # Your code here
    pass

# Test
text = "hello world hello python world"
print(count_words(text))  # {'hello': 2, 'world': 2, 'python': 1}
```

## Level 5: Dictionaries

### Exercise 5.1: Phone Book
Create a simple phone book program with these functions:
```python
def add_contact(phonebook, name, number):
    # Add a contact
    pass

def search_contact(phonebook, name):
    # Search for a contact
    pass

def delete_contact(phonebook, name):
    # Delete a contact
    pass

# Test
phonebook = {}
add_contact(phonebook, "Alice", "555-1234")
add_contact(phonebook, "Bob", "555-5678")
print(search_contact(phonebook, "Alice"))  # 555-1234
```

### Exercise 5.2: Student Grades
Create a system to manage student grades:
```python
students = {
    "Alice": [85, 90, 88],
    "Bob": [70, 75, 72],
    "Charlie": [90, 95, 92]
}

def calculate_average_grade(students, name):
    # Return average grade for a student
    pass

def find_top_student(students):
    # Return name of student with highest average
    pass
```

## Level 6: Functions

### Exercise 6.1: Prime Number Checker
Write a function to check if a number is prime.
```python
def is_prime(n):
    # Your code here
    pass

# Test
print(is_prime(7))   # True
print(is_prime(10))  # False
```

### Exercise 6.2: Fibonacci Sequence
Create a function that generates the first n numbers of the Fibonacci sequence.
```python
def fibonacci(n):
    # Your code here
    pass

# Test
print(fibonacci(10))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

### Exercise 6.3: Password Validator
Write a function that validates a password based on these rules:
- At least 8 characters long
- Contains at least one uppercase letter
- Contains at least one lowercase letter
- Contains at least one digit
- Contains at least one special character (!@#$%^&*)

## Level 7: File Operations

### Exercise 7.1: File Reader
Write a program that:
- Reads a text file
- Counts the number of lines, words, and characters
- Prints the statistics

### Exercise 7.2: CSV Handler
Create functions to:
- Write data to a CSV file
- Read data from a CSV file
- Calculate statistics from CSV data

## Level 8: Classes

### Exercise 8.1: Bank Account
Create a BankAccount class with:
- Attributes: account_number, holder_name, balance
- Methods: deposit, withdraw, get_balance
- Withdraw should check for sufficient funds

```python
class BankAccount:
    def __init__(self, account_number, holder_name, initial_balance=0):
        # Your code here
        pass

# Test
account = BankAccount("12345", "Alice", 1000)
account.deposit(500)
print(account.get_balance())  # 1500
account.withdraw(200)
print(account.get_balance())  # 1300
```

### Exercise 8.2: Shopping Cart
Create a ShoppingCart class that:
- Can add items with name, price, and quantity
- Can remove items
- Can calculate total price
- Can apply discount codes

## Challenge Exercises

### Challenge 1: Text-Based Game
Create a simple text-based adventure game where:
- Player can move between rooms
- Each room has a description
- Player can pick up and use items
- There's a goal to achieve

### Challenge 2: To-Do List Manager
Build a complete to-do list application that:
- Adds tasks with priority and due date
- Marks tasks as complete
- Lists all tasks (with filter options)
- Saves tasks to a file
- Loads tasks from a file

### Challenge 3: Simple Calculator with History
Create a calculator that:
- Performs basic operations (+, -, *, /, **)
- Keeps history of all calculations
- Can recall previous results
- Can save/load history from file

---

## Solutions

### Solution 1.1: Personal Info
```python
name = input("What is your name? ")
age = int(input("What is your age? "))

print(f"Name in uppercase: {name.upper()}")
print(f"Years until 100: {100 - age}")
print(f"Name repeated: {name * age}")
```

### Solution 1.2: Temperature Converter
```python
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = celsius * 9/5 + 32
print(f"{celsius}°C = {fahrenheit}°F")
```

### Solution 1.3: Simple Calculator
```python
num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    result = num1 / num2 if num2 != 0 else "Error: Division by zero"
else:
    result = "Invalid operator"

print(f"Result: {result}")
```

### Solution 2.1: Odd or Even
```python
def is_even(number):
    return number % 2 == 0
```

### Solution 2.2: Grade Classifier
```python
def get_letter_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
```

### Solution 2.3: Leap Year Checker
```python
def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False
```

### Solution 3.1: Sum and Average
```python
def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
    # Or simply: return sum(numbers)

def calculate_average(numbers):
    if not numbers:
        return 0
    return calculate_sum(numbers) / len(numbers)
```

### Solution 3.2: Find Maximum
```python
def find_max(numbers):
    if not numbers:
        return None

    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num
```

### Solution 3.3: Reverse a List
```python
def reverse_list(lst):
    reversed_lst = []
    for i in range(len(lst) - 1, -1, -1):
        reversed_lst.append(lst[i])
    return reversed_lst

# Alternative using two pointers
def reverse_list_in_place(lst):
    left = 0
    right = len(lst) - 1
    while left < right:
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1
    return lst
```

### Solution 3.4: FizzBuzz
```python
for i in range(1, 101):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

### Solution 4.1: Palindrome Checker
```python
def is_palindrome(text):
    # Remove spaces and convert to lowercase
    clean_text = ''.join(text.lower().split())
    # Compare with reversed version
    return clean_text == clean_text[::-1]
```

### Solution 4.2: Count Vowels
```python
def count_vowels(text):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
    # Or: return sum(1 for char in text if char.lower() in 'aeiou')
```

### Solution 4.3: Word Counter
```python
def count_words(text):
    words = text.lower().split()
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    return word_count
```

### Solution 6.1: Prime Number Checker
```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```

### Solution 6.2: Fibonacci Sequence
```python
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]

    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib
```

### Solution 8.1: Bank Account
```python
class BankAccount:
    def __init__(self, account_number, holder_name, initial_balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def get_balance(self):
        return self.balance
```

---

## Practice Tips

1. **Start Simple**: Don't jump to hard exercises immediately
2. **Test Often**: Run your code frequently to catch errors early
3. **Use Print Statements**: Debug by printing intermediate values
4. **Read Errors**: Error messages tell you what went wrong
5. **Don't Copy-Paste**: Type out solutions to build muscle memory
6. **Modify Solutions**: Change the examples to understand them better
7. **Build Projects**: Combine multiple concepts in real applications

Happy coding!

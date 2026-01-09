# Object-Oriented Programming in Python

## Introduction to OOP

Object-Oriented Programming (OOP) is a programming paradigm that organizes code around objects and data rather than actions and logic. Python fully supports OOP principles.

### Four Pillars of OOP

1. **Encapsulation**: Bundling data and methods that operate on that data
2. **Abstraction**: Hiding complex implementation details
3. **Inheritance**: Creating new classes from existing ones
4. **Polymorphism**: Using a single interface for different data types

## Classes and Objects

### Basic Class Definition

```python
class Dog:
    """A simple Dog class"""

    # Class attribute (shared by all instances)
    species = "Canis familiaris"

    # Constructor (initializer)
    def __init__(self, name, age):
        # Instance attributes
        self.name = name
        self.age = age

    # Instance method
    def bark(self):
        return f"{self.name} says Woof!"

    # Method with parameters
    def description(self):
        return f"{self.name} is {self.age} years old"

# Creating objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Lucy", 5)

# Accessing attributes and methods
print(dog1.name)          # Buddy
print(dog1.bark())        # Buddy says Woof!
print(Dog.species)        # Canis familiaris
```

### The `self` Parameter

```python
class Person:
    def __init__(self, name, age):
        # self refers to the instance being created
        self.name = name
        self.age = age

    def greet(self):
        # self is required to access instance attributes
        return f"Hello, I'm {self.name}"

# self is automatically passed when calling methods
person = Person("Alice", 30)
print(person.greet())  # Hello, I'm Alice
```

## Inheritance

### Basic Inheritance

```python
# Parent class (base class)
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

    def move(self):
        return f"{self.name} is moving"

# Child class (derived class)
class Dog(Animal):
    def speak(self):
        # Override parent method
        return "Woof!"

    def fetch(self):
        # Add new method
        return f"{self.name} is fetching"

class Cat(Animal):
    def speak(self):
        return "Meow!"

# Using inherited classes
dog = Dog("Buddy")
cat = Cat("Whiskers")

print(dog.speak())    # Woof! (overridden)
print(dog.move())     # Buddy is moving (inherited)
print(dog.fetch())    # Buddy is fetching (new method)

print(cat.speak())    # Meow! (overridden)
print(cat.move())     # Whiskers is moving (inherited)
```

### super() Function

```python
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def info(self):
        return f"{self.name} is a {self.species}"

class Dog(Animal):
    def __init__(self, name, breed):
        # Call parent class constructor
        super().__init__(name, "Dog")
        self.breed = breed

    def info(self):
        # Call parent method and extend it
        parent_info = super().info()
        return f"{parent_info}, breed: {self.breed}"

dog = Dog("Buddy", "Golden Retriever")
print(dog.info())  # Buddy is a Dog, breed: Golden Retriever
```

### Multiple Inheritance

```python
class Flying:
    def fly(self):
        return "I can fly!"

class Swimming:
    def swim(self):
        return "I can swim!"

class Duck(Flying, Swimming):
    def quack(self):
        return "Quack!"

duck = Duck()
print(duck.fly())     # I can fly!
print(duck.swim())    # I can swim!
print(duck.quack())   # Quack!
```

## Encapsulation

### Public, Protected, and Private Attributes

```python
class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number    # Public attribute
        self._owner = None                      # Protected (convention: single underscore)
        self.__balance = balance                # Private (name mangling: double underscore)

    # Getter method
    def get_balance(self):
        return self.__balance

    # Setter method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

account = BankAccount("123456", 1000)
print(account.account_number)   # 123456 (accessible)
print(account._owner)           # None (accessible but "protected")
# print(account.__balance)      # AttributeError (name mangled)
print(account.get_balance())    # 1000 (access through method)

account.deposit(500)
print(account.get_balance())    # 1500
```

### Property Decorators

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    # Getter
    @property
    def celsius(self):
        return self._celsius

    # Setter
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

    # Another property
    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self._celsius = (value - 32) * 5/9

temp = Temperature(25)
print(temp.celsius)      # 25 (using getter)
temp.celsius = 30        # Using setter
print(temp.fahrenheit)   # 86.0

temp.fahrenheit = 86
print(temp.celsius)      # 30.0
```

## Polymorphism

### Method Overriding

```python
class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

# Polymorphism in action
shapes = [Rectangle(5, 10), Circle(7), Rectangle(3, 4)]

for shape in shapes:
    print(f"Area: {shape.area()}")
```

### Duck Typing

```python
class Duck:
    def speak(self):
        return "Quack"

class Person:
    def speak(self):
        return "Hello"

class Car:
    def honk(self):
        return "Beep"

def make_it_speak(thing):
    # "If it walks like a duck and talks like a duck, it's a duck"
    try:
        print(thing.speak())
    except AttributeError:
        print("This thing can't speak!")

make_it_speak(Duck())     # Quack
make_it_speak(Person())   # Hello
make_it_speak(Car())      # This thing can't speak!
```

## Special (Magic) Methods

### Common Magic Methods

```python
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    # String representation (for print)
    def __str__(self):
        return f"{self.title} by {self.author}"

    # Developer representation
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    # Length
    def __len__(self):
        return self.pages

    # Comparison
    def __eq__(self, other):
        return self.pages == other.pages

    def __lt__(self, other):
        return self.pages < other.pages

    # Addition
    def __add__(self, other):
        total_pages = self.pages + other.pages
        return Book(f"{self.title} & {other.title}",
                    f"{self.author} & {other.author}",
                    total_pages)

book1 = Book("Python Basics", "John Doe", 200)
book2 = Book("Advanced Python", "Jane Smith", 350)

print(book1)              # Python Basics by John Doe
print(len(book1))         # 200
print(book1 < book2)      # True
combined = book1 + book2
print(combined)           # Python Basics & Advanced Python by John Doe & Jane Smith
```

### Container Magic Methods

```python
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    # Make it iterable
    def __iter__(self):
        return iter(self.songs)

    # Get item by index
    def __getitem__(self, index):
        return self.songs[index]

    # Set item by index
    def __setitem__(self, index, value):
        self.songs[index] = value

    # Length
    def __len__(self):
        return len(self.songs)

    # Contains
    def __contains__(self, song):
        return song in self.songs

    # Add song
    def add_song(self, song):
        self.songs.append(song)

playlist = Playlist("My Favorites")
playlist.add_song("Song A")
playlist.add_song("Song B")
playlist.add_song("Song C")

print(len(playlist))           # 3
print("Song A" in playlist)    # True
print(playlist[0])             # Song A

for song in playlist:
    print(song)
```

## Class Methods and Static Methods

### Class Methods

```python
class Person:
    population = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.population += 1

    @classmethod
    def from_birth_year(cls, name, birth_year):
        """Alternative constructor"""
        current_year = 2024
        age = current_year - birth_year
        return cls(name, age)

    @classmethod
    def get_population(cls):
        """Access class attributes"""
        return cls.population

# Regular instantiation
person1 = Person("Alice", 30)

# Using class method as alternative constructor
person2 = Person.from_birth_year("Bob", 1990)

print(person2.age)               # 34
print(Person.get_population())   # 2
```

### Static Methods

```python
class MathOperations:
    @staticmethod
    def add(x, y):
        """Doesn't need access to class or instance"""
        return x + y

    @staticmethod
    def multiply(x, y):
        return x * y

    @staticmethod
    def is_even(num):
        return num % 2 == 0

# Call without creating an instance
print(MathOperations.add(5, 3))        # 8
print(MathOperations.is_even(10))      # True
```

## Abstract Base Classes

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    """Abstract base class"""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def speak(self):
        """Must be implemented by subclasses"""
        pass

    @abstractmethod
    def move(self):
        """Must be implemented by subclasses"""
        pass

    def sleep(self):
        """Concrete method (optional to override)"""
        return f"{self.name} is sleeping"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

    def move(self):
        return f"{self.name} is running"

# Cannot instantiate abstract class
# animal = Animal("Generic")  # TypeError

# Must implement all abstract methods
dog = Dog("Buddy")
print(dog.speak())  # Buddy says Woof!
print(dog.sleep())  # Buddy is sleeping
```

## Composition vs Inheritance

### Inheritance (IS-A relationship)

```python
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()  # Car HAS-AN Engine

    def start(self):
        return self.engine.start()

car = Car()
print(car.start())  # Engine started
```

### When to Use Each

**Use Inheritance when:**
- There's a clear "IS-A" relationship
- Child class is a specialized version of parent
- You want to leverage polymorphism

**Use Composition when:**
- There's a "HAS-A" relationship
- You need more flexibility
- You want to avoid deep inheritance hierarchies

## Design Patterns

### Singleton Pattern

```python
class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self.connected = False

    def connect(self):
        self.connected = True
        return "Connected to database"

# Always returns the same instance
db1 = Database()
db2 = Database()
print(db1 is db2)  # True
```

### Factory Pattern

```python
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class AnimalFactory:
    @staticmethod
    def create_animal(animal_type):
        if animal_type.lower() == "dog":
            return Dog()
        elif animal_type.lower() == "cat":
            return Cat()
        else:
            raise ValueError(f"Unknown animal type: {animal_type}")

# Using the factory
animal = AnimalFactory.create_animal("dog")
print(animal.speak())  # Woof!
```

## Best Practices

### 1. Single Responsibility Principle
```python
# Bad: Class doing too many things
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def save_to_database(self):
        # Database logic here
        pass

    def send_email(self):
        # Email logic here
        pass

# Good: Separate responsibilities
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class UserRepository:
    def save(self, user):
        # Database logic here
        pass

class EmailService:
    def send_to(self, user):
        # Email logic here
        pass
```

### 2. Use Properties for Computed Attributes
```python
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return 3.14159 * self.radius ** 2

    @property
    def circumference(self):
        return 2 * 3.14159 * self.radius

circle = Circle(5)
print(circle.area)  # Access like an attribute
```

### 3. Don't Use Mutable Default Arguments
```python
# Bad
class ShoppingCart:
    def __init__(self, items=[]):
        self.items = items  # Dangerous!

# Good
class ShoppingCart:
    def __init__(self, items=None):
        self.items = items if items is not None else []
```

## Practice Exercises

### Exercise 1: Library System
```python
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            return True
        return False

    def return_book(self):
        self.is_borrowed = False

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def borrow_book(self, isbn):
        book = self.find_book(isbn)
        if book and book.borrow():
            return f"Borrowed: {book.title}"
        return "Book not available"

# Usage
library = Library()
book1 = Book("Python Basics", "John Doe", "12345")
library.add_book(book1)
print(library.borrow_book("12345"))
```

### Exercise 2: Banking System
Create a banking system with:
- Account class with deposit, withdraw methods
- SavingsAccount (earns interest)
- CheckingAccount (has overdraft protection)
- Bank class to manage multiple accounts

## Summary

OOP in Python provides:
- Code organization and reusability
- Modeling real-world concepts
- Encapsulation and data hiding
- Inheritance for code reuse
- Polymorphism for flexibility

Master these concepts to write more maintainable and scalable code!

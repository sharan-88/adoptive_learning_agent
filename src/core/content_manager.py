from .models import Lesson, Assessment, LearningPath
from typing import Dict, List

class ContentManager:
    """Simple content manager for Python lessons"""
    
    def __init__(self):
        self.python_path = self._create_python_path()
    
    def _create_python_path(self) -> LearningPath:
        """Create a simple Python learning path"""
        
        lessons = [
            Lesson(
                title="Python Basics - Variables and Data Types",
                content="""
# Python Basics - Variables and Data Types

## What you'll learn:
- How to create variables
- Different data types in Python
- Basic operations

## Content:
Variables are containers for storing data values. In Python, you don't need to declare the type of a variable.

```python
# Creating variables
name = "John"
age = 25
height = 1.75
is_student = True

# Data types
print(type(name))      # <class 'str'>
print(type(age))       # <class 'int'>
print(type(height))    # <class 'float'>
print(type(is_student)) # <class 'bool'>
```

## Practice:
Try creating variables for your name, age, and favorite number.
                """,
                difficulty="easy",
                duration=15,
                order=1
            ),
            
            Lesson(
                title="Python Loops - For and While",
                content="""
# Python Loops - For and While

## What you'll learn:
- For loops for iterating over sequences
- While loops for conditional repetition
- Loop control with break and continue

## Content:
Loops allow you to execute a block of code multiple times.

```python
# For loop
for i in range(5):
    print(f"Number: {i}")

# While loop
count = 0
while count < 3:
    print(f"Count: {count}")
    count += 1

# Loop with break
for i in range(10):
    if i == 5:
        break
    print(i)
```

## Practice:
Create a loop that prints even numbers from 2 to 10.
                """,
                difficulty="easy",
                duration=20,
                order=2
            ),
            
            Lesson(
                title="Python Functions",
                content="""
# Python Functions

## What you'll learn:
- How to define functions
- Parameters and return values
- Function scope

## Content:
Functions are reusable blocks of code that perform specific tasks.

```python
# Basic function
def greet(name):
    return f"Hello, {name}!"

# Function with multiple parameters
def add_numbers(a, b):
    result = a + b
    return result

# Function with default parameters
def greet_with_title(name, title="Mr."):
    return f"Hello, {title} {name}!"

# Using functions
message = greet("Alice")
sum_result = add_numbers(5, 3)
formal_greeting = greet_with_title("Bob", "Dr.")
```

## Practice:
Create a function that calculates the area of a rectangle.
                """,
                difficulty="medium",
                duration=25,
                order=3
            ),
            
            Lesson(
                title="Python Data Structures - Lists and Dictionaries",
                content="""
# Python Data Structures - Lists and Dictionaries

## What you'll learn:
- Working with lists
- Dictionary operations
- Common methods and operations

## Content:
Data structures help organize and store data efficiently.

```python
# Lists
fruits = ["apple", "banana", "orange"]
fruits.append("grape")
fruits.remove("banana")
print(fruits[0])  # apple

# Dictionaries
person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
person["email"] = "john@example.com"
print(person["name"])  # John

# List comprehension
squares = [x**2 for x in range(5)]
print(squares)  # [0, 1, 4, 9, 16]
```

## Practice:
Create a list of your favorite movies and a dictionary with your personal information.
                """,
                difficulty="medium",
                duration=30,
                order=4
            ),
            
            Lesson(
                title="Python Error Handling",
                content="""
# Python Error Handling

## What you'll learn:
- Try-except blocks
- Handling different types of errors
- Best practices for error handling

## Content:
Error handling helps your program continue running even when errors occur.

```python
# Basic try-except
try:
    number = int(input("Enter a number: "))
    result = 10 / number
    print(f"Result: {result}")
except ValueError:
    print("Please enter a valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print(f"An error occurred: {e}")

# Try-except with else and finally
try:
    file = open("data.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File not found")
else:
    print("File read successfully")
finally:
    print("This always runs")
```

## Practice:
Create a function that safely converts a string to an integer.
                """,
                difficulty="hard",
                duration=35,
                order=5
            )
        ]
        
        assessments = [
            Assessment(
                lesson_id=lessons[0].id,
                questions=[
                    "What is a variable in Python?",
                    "How do you create a variable named 'age' with value 25?",
                    "What data type is 3.14?",
                    "What data type is True?",
                    "How do you check the type of a variable?"
                ],
                answers=[
                    "A container for storing data values",
                    "age = 25",
                    "float",
                    "bool",
                    "type() function"
                ],
                passing_score=80
            ),
            
            Assessment(
                lesson_id=lessons[1].id,
                questions=[
                    "What does a for loop do?",
                    "How do you create a loop that runs 5 times?",
                    "What does break do in a loop?",
                    "What does continue do in a loop?",
                    "How do you create a while loop?"
                ],
                answers=[
                    "Iterates over a sequence",
                    "for i in range(5):",
                    "Exits the loop immediately",
                    "Skips to next iteration",
                    "while condition:"
                ],
                passing_score=80
            ),
            
            Assessment(
                lesson_id=lessons[2].id,
                questions=[
                    "How do you define a function in Python?",
                    "What keyword is used to return a value?",
                    "What are parameters in a function?",
                    "How do you call a function?",
                    "What is function scope?"
                ],
                answers=[
                    "def function_name():",
                    "return",
                    "Input values for the function",
                    "function_name()",
                    "Where variables are accessible"
                ],
                passing_score=80
            )
        ]
        
        return LearningPath(
            subject="Python",
            lessons=lessons,
            assessments=assessments
        )
    
    def get_lesson(self, lesson_id: str) -> Lesson:
        """Get a specific lesson by ID"""
        for lesson in self.python_path.lessons:
            if lesson.id == lesson_id:
                return lesson
        return None
    
    def get_assessment(self, lesson_id: str) -> Assessment:
        """Get assessment for a specific lesson"""
        for assessment in self.python_path.assessments:
            if assessment.lesson_id == lesson_id:
                return assessment
        return None
    
    def get_next_lesson(self, current_lesson_index: int) -> Lesson:
        """Get the next lesson in sequence"""
        if current_lesson_index < len(self.python_path.lessons) - 1:
            return self.python_path.lessons[current_lesson_index + 1]
        return None
    
    def get_learning_path(self) -> LearningPath:
        """Get the complete learning path"""
        return self.python_path

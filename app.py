# this is a comment

import operator


print("================================")
name = input("TopLine")
print("================================")

height = 167.5
print("Height is: " + str(height))

age = 30
print("Age is: " + str(age))

numberOne = 5
print("numberOne is: " + str(numberOne))

numberTwo = 10
print("numberTwo is: " + str(numberTwo))

user_school = "Emobilis Tech School"
print(user_school)  




user_name = "Kelvin Synthesis 31"
print(" Hello, " + user_name + "! Welcome to Emobilis Tech School❤️.")


birth_year = 2006
current_year = 2026
age = current_year - int(birth_year)
print("You are " + str(age) + " years old.")



user_class = "Knight"
print("Hello, " + user_name + "! You are in " + user_class + " class at Hogwarts School of Witchcraft and Wizardry.")

w = 15
a = 52
print("Division of w and a is: " + str(w / a))  # Output: 3.0
print(w/a)  # Output: 3.0

a = 5
b = 10  
sum = a + b
print(sum)
print(a + b)  # Output: 15

output = a * b
print("output is: " + str(output))
print(type(output))
print(a * b)  # Output: 50

output1 = a > b
print("output1 is: " + str(output1))
print(type(output1))


x = 10
x += 5
print("sum of x is: " + str(x))  # Output: 15


y = 20
y -= 3  
print("sub of y is: " + str(y))  # Output: 17

z = 4
z *= 2  
print("mult of z is: " + str(z))  # Output: 8

"""
BOOLEAN OPERATORS
1. AND (&&): Returns true if both operands are true.
2. OR (||): Returns true if at least one of the operands is true.    
3. NOT (!): Returns true if the operand is false, and false if the operand is true.

"""

height = 170
weight = 65

print(height > 160 and weight < 70)  # True , True > Output: True, because both conditions are true
print(height > 180 or weight > 70)    # False, False > Output: False, because both conditions are false
print(not (height < 160))              # Output: True, because height is not less than 160



name = "califrogistics"
print(name[2:7])  # Output: "lifro" because it extracts characters from index 2 to 6 (7 is exclusive)


name_2 = "chronicles of narnia"
print(name_2[0:8])  # Output: "chronicl" because it extracts characters from index 0 to 7 (8 is exclusive)

print(f"Hello, {user_name}! welcome to {user_school} where you will learn programming and become a software developer.  We are excited to have you on this journey of learning and growth. Let's get started and make the most of your time here at {user_school}!")

user_school = " Hogwarts School of Witchcraft and Wizardry"
user_age = 19

print(f"Hello, {user_name} since you are now at your peak age of {user_age}. You will be attending {user_class} class practice at the prestigious {user_school}. Thank you ❤️.!")

"""
FUNCTIONS TYPES
1. Built-in Functions: These are functions that are provided by the programming language or environment. They are ready to use and perform common tasks. Examples include print(), input(), len(), etc.
2. User-defined Functions: These are functions that you create yourself to perform specific tasks. You can define your own functions to encapsulate code and make it reusable. User-defined functions allow you to break down complex problems into smaller, more manageable pieces. You can specify parameters for the function, perform operations, and return values if needed.  
3. Anonymous Functions (Lambda Functions): These are functions that are defined without a name. They are often used for short, simple operations and are typically defined using the lambda keyword. Lambda functions can take any number of arguments but can only have one expression. They are commonly used in situations where a small function is needed for a short period of time, such as in functional programming or when working with higher-order functions.
4. Recursive Functions: These are functions that call themselves in order to solve a problem. Recursive functions typically have a base case that stops the recursion and a recursive case that breaks the problem into smaller subproblems. They can be used to solve problems that can be defined in terms of smaller instances of the same problem, such as calculating factorials or traversing a tree structure.
5. Generator Functions: These are functions that use the yield keyword to produce a sequence of values. Generator functions allow you to create iterators that can be used in a for loop or with the next() function. They are useful for generating large sequences of data without having to store them all in memory at once. Generator functions can be used to create infinite sequences or to generate values on-the-fly as needed.
6. Higher-Order Functions: These are functions that can take other functions as arguments or return functions as their result. Higher-order functions allow you to treat functions as first-class citizens, meaning you can pass them around just like any other data type. They are commonly used in functional programming and can be used to create more flexible and reusable code. Examples of higher-order functions include map(), filter(), and reduce().   
7. Callback Functions: These are functions that are passed as arguments to other functions and are executed at a later time. Callback functions are often used in asynchronous programming or event-driven programming to handle events or perform actions after a certain operation is completed. They allow you to specify what should happen once a particular task is finished, such as when a user clicks a button or when data is received from an API. Callback functions can be defined as regular functions or as anonymous functions (lambda functions) depending on the context in which they are used.
A function is a reusable block of code that performs a specific task. It allows you to organize your code into smaller, manageable pieces and promotes code reusability. Functions can take input parameters, perform operations, and return output.            

"""

def greet_user():
    print("Hello Kelvin")


greet_user()  # Output: Hello Kelvin




def greet(name):
    print(f"Hello, {name}")

greet("Kelvin")  # Output: Hello, Kelvin
greet("Gwen")  # Output: Hello, Gwen
greet("Joseph")  # Output: Hello, Joseph    


def make_coffee():
    print("Boil half a cup of water.")
    print("Add a teaspoon of coffee powder and milk to the boiling water.")
    print("Stir well while addind scoops of sugar and let it brew for a few minutes.")
    print("Pour the coffee into your favourite mug and enjoy!")

make_coffee()  # Output: Steps to make coffee


def welcome_message(name, school):
    print(f"Hello, {name}! Welcome to {school}.")

welcome_message("Asta", "Hogwarts School of Witchcraft and Wizardry")  # Output: Hello, Asta! Welcome to Hogwarts School of Witchcraft and Wizardry.

def age_message(name, age):
    print(f"Hi {name}, you are {age} years old.")

age_message("Yuki", 25)  # Output: Hi Yuki, you are 25 years old.

def calculate_area_of_rectangle(length, width):
    area = length * width
    return area

length = 35
width = 26
area = calculate_area_of_rectangle(length, width)
print(f"The area of the rectangle of length {length} cm and width {width} cm is: {area}")  # Output: The area of the rectangle of length 5 and width 3 is: 15

print("================================")
name = input("BottomLine")
print("================================")


         





































    





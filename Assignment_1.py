"""
Task 1: Perform Basic Mathematical Operations
Problem Statement: Write a Python program that does the following:
1.  Takes two numbers as input from the user.
2.  Performs the basic mathematical operations on these two numbers:
o	Addition
o	Subtraction
o	Multiplication
o	Division
3.  Displays the results of each operation on the screen.
"""

number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))

print("Addition: ", number1 + number2)
print("Subtraction: ", number1 - number2)
print("Multiplication: ", number1 * number2)
print("Division: ", number1 / number2)

"""
Task 2: Create a Personalized Greeting
Problem Statement: Write a Python program that:
1.  Takes a user's first name and last name as input.
2.  Concatenates the first name and last name into a full name.
3.  Prints a personalized greeting message using the full name.
"""

first_name = input("Enter first name: ")
last_name = input("Enter last name: ")

print("Hello", first_name + " " + last_name, "welcome to the python program")
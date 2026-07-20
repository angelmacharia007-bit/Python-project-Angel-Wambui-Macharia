# selection.py
# Demonstrates: if, if...else, and if...elif...else selection structures

# Example 1: Simple if statement
temperature = 30
if temperature > 25:
    print("It is a hot day.")

# Example 2: if...else - determine whether a student passed or failed
score = 45
if score >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")

# checking even or odd
# number = int(input("Enter a number: "))
number = 10 # hardcoded so it runs without asking
if number % 2 == 0:
    print(number, "is even.")
else:
    print(number, "is odd.")

# Example 4: if...elif...else - find the largest of three numbers
num1 = 12
num2 = 45
num3 = 7

if num1 >= num2 and num1 >= num3:
    largest = num1
elif num2 >= num1 and num2 >= num3:
    largest = num2
else:
    largest = num3

print(f"The largest number among {num1}, {num2}, {num3} is {largest}")

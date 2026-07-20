# user_defined_functions.py
# Demonstrates: user-defined functions

# 1. Function to add two numbers
def add_numbers(a, b):
    # adds two numbers together
    return a + b


# 2. Function to find the area of a rectangle
def rectangle_area(length, width):
    """Returns the area of a rectangle given its length and width."""
    return length * width


# 3. Function to determine whether a number is prime
def is_prime(n):
    """Returns True if n is a prime number, False otherwise."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):  # only need to check up to the square root of n
        if n % i == 0:
            return False  # found a divisor, so it's not prime
    return True

def factorial(n):
    # gets factorial using a loop
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result


# 5. Function to display a student's details
def display_student(name, admission_number, course):
    # prints out student info
    print(f"Name: {name}")
    print(f"Admission Number: {admission_number}")
    print(f"Course: {course}")


print("5 + 7 =", add_numbers(5, 7))
print("Area of 10x4 =", rectangle_area(10, 4))
print("Is 17 prime?", is_prime(17))
print("Is 18 prime?", is_prime(18))
print("Factorial of 5 =", factorial(5))

print("\nStudent details:")
display_student("Hirum Kiarie", "t006/303976/2024", "Diploma in Computer Science")

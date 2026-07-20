
# Demonstrates: at least 10 Python built-in functions

numbers = [4, 8, 15, 16, 23, 42]

# 1. len() - returns the number of items
print("len(numbers):", len(numbers))

# 2. max() - returns the largest item
print("max(numbers):", max(numbers))

# 3. min() - returns the smallest item
print("min(numbers):", min(numbers))

# 4. sum() - returns the total of all items
print("sum(numbers):", sum(numbers))

# 5. type() - returns the data type of an object
print("type(numbers):", type(numbers))

# sorted makes a new list that is sorted
print("sorted:", sorted(numbers, reverse=True))

print("abs:", abs(-25))         # positive value
print("round:", round(3.14159, 2)) # round to 2 decimal places

# input asks the user for something
# name = input("Enter your name: ")
name = "Student" # hardcoded so it runs
print("Hello,", name)

# Bonus built-in functions
# 11. str() - converts a value to a string
print("str(100):", str(100), type(str(100)))

# 12. int() - converts a value to an integer
print("int('50'):", int("50"))

# 13. list() - converts an iterable into a list
print("list(range(5)):", list(range(5)))

# lambda_functions.py
# lambdas are short functions without a name

# 1. Lambda function to add two numbers
add = lambda a, b: a + b
print("add(3, 4):", add(3, 4))

# multiply lambda
multiply = lambda a, b: a * b
print("multiply(3, 4):", multiply(3, 4))

# sorting by the last letter
words = ["banana", "kiwi", "apple", "fig"]
sorted_words = sorted(words, key=lambda w: w[-1])
print("Sorted by last letter:", sorted_words)

# Another sorting example: sort a list of tuples by the second value
students = [("Ann", 75), ("Ben", 60), ("Cate", 90)]
students_sorted = sorted(students, key=lambda s: s[1], reverse=True)
print("Students sorted by score:", students_sorted)

# filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda n: n % 2 == 0, numbers))
print("Even numbers:", even_numbers)

# map to square numbers
squares = list(map(lambda n: n ** 2, numbers))
print("Squares:", squares)

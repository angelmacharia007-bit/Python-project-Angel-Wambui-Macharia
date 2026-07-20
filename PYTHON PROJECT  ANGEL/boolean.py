# boolean.py
# this file shows how booleans work in python

# boolean variables can only be True or False
is_student = True
is_graduated = False

print("is_student =", is_student)
print("is_graduated =", is_graduated)

# when you compare two values you get a boolean result
x = 10
y = 20

print("x == y (equal to):", x == y)
print("x != y (not equal to):", x != y)
print("x > y (greater than):", x > y)
print("x < y (less than):", x < y)
print("x >= y (greater than or equal to):", x >= y)
print("x <= y (less than or equal to):", x <= y)

# booleans are used in conditions
score = 75
passed = score >= 50
print("Did the student pass?", passed)

# checking the type
print("type of is_student:", type(is_student))

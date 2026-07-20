# looping.py
# using for loops and while loops

# 1. For loop - print numbers from 1 to 20
print("Numbers from 1 to 20:")
for i in range(1, 21):  # range(1, 21) generates numbers 1 through 20
    print(i, end=" ")
print()  # blank line for readability

# 2. For loop - multiplication table of a number entered by the user
number = int(input("\nEnter a number to see its multiplication table: "))
print(f"Multiplication table of {number}:")
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

# 3. While loop - sum of numbers from 1 to 100
total = 0
count = 1
while count <= 100:
    total += count  # same as total = total + count
    count += 1
print("\nSum of numbers from 1 to 100:", total)

# 4. Print only even numbers between 1 and 50
print("\nEven numbers between 1 and 50:")
for number in range(1, 51):
    if number % 2 == 0:
        print(number, end=" ")
print()

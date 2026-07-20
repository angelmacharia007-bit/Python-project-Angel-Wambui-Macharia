# string.py
# Demonstrates: string creation, concatenation, indexing, slicing, and string methods

# Creating strings
first_name = "Peter"
last_name = "Kaigha"

# joining strings together is called concatenation
full_name = first_name + " " + last_name
print("Full name:", full_name)

# indexing - you can get one letter using its position (starts at 0)
print("First letter:", full_name[0])
print("Last letter:", full_name[-1])  # -1 gives you the last one

# slicing - getting part of a string
print("First 4 characters:", full_name[0:4])
print("From index 5 to end:", full_name[5:])

# some useful string methods
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())
print("Replace:", full_name.replace("John", "Peter"))
print("Split into list:", full_name.split(" "))

# length of the string
print("Length:", len(full_name))

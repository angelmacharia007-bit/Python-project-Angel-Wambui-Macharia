# tuple.py
# tuples are like lists but you cant change them after creating them

# creating a tuple
coordinates = (10, 20, 30)
print("Tuple:", coordinates)

# getting elements by index
print("First one:", coordinates[0])
print("Second one:", coordinates[1])
print("Last one:", coordinates[-1])

# if we try to change a tuple, it will give an error
# coordinates[0] = 99 # this would cause a TypeError!

# showing the error safely
try:
    coordinates[0] = 99
except TypeError as error:
    print("Error:", error)

# a trick to change a tuple: make it a list, change it, then make it a tuple again
temp_list = list(coordinates)
temp_list[0] = 99
coordinates_modified = tuple(temp_list)
print("Modified tuple:", coordinates_modified)

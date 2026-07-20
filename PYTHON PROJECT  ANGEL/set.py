# set.py
# sets are for storing unique items

# creating a set with curly braces
colors = {"red", "green", "blue"}
print("Original set:", colors)

# adding an item
colors.add("yellow")
print("After adding yellow:", colors)

# removing an item
colors.remove("green")
print("After removing green:", colors)

# sets remove duplicates automatically!
numbers = [1, 2, 2, 3, 3, 3, 4]
unique_numbers = set(numbers)
print("List with duplicates:", numbers)
print("Set (duplicates gone):", unique_numbers)

# adding a duplicate doesn't do anything
colors.add("red")
print("Trying to add red again:", colors)

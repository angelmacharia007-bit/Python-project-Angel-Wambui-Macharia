# list.py
# showing how lists work - adding, removing, updating items

fruits = ["apple", "banana", "mango"]
print("Original list:", fruits)

# append adds to the end of the list
fruits.append("orange")
print("After append:", fruits)

# insert adds at a specific position
fruits.insert(1, "grape")
print("After insert at position 1:", fruits)

# remove deletes an item by its value
fruits.remove("banana")
print("After removing banana:", fruits)

# you can change an item by using its index
fruits[0] = "pineapple"
print("After changing index 0 to pineapple:", fruits)

# loop through the list to print each item
print("Items in the list:")
for fruit in fruits:
    print("-", fruit)

# how many items are in the list
print("Number of items:", len(fruits))

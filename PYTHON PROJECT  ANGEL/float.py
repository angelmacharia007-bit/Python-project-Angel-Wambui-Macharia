# float.py
# Demonstrates: creating float variables and performing calculations with decimals

# Creating float variables
price = 250.75
quantity = 3.5

print("price =", price)
print("quantity =", quantity)

# multiply price by quantity to get total
total_cost = price * quantity
print("Total cost:", total_cost)

# divide to get average
average = price / quantity
print("Average:", average)

# round to 2 decimal places
rounded_average = round(average, 2)
print("Rounded average:", rounded_average)

# converting an integer to float
whole_number = 10
converted = float(whole_number)
print("10 as a float:", converted)

# type check
print("type of price:", type(price))

# dictionary.py
# a dictionary stores data as key-value pairs

# creating a dictionary for a student
student = {
    "name": "Alice Wanjiru",
    "age": 21,
    "course": "Computer Science",
    "grade": "A"
}
print("Student:", student)

# getting values using the key
print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student.get("course"))  # .get() is safer to use

# updating a value
student["grade"] = "A+"
print("After updating grade:", student)

# adding a new key
student["year_of_study"] = 3
print("After adding year of study:", student)

# loop through all keys and values
print("All student details:")
for key, value in student.items():
    print(f"{key}: {value}")

# class_variables.py
# showing class variables vs instance variables

class Student:
    # Class variable - shared by ALL objects of this class
    school_name = "The Cooperative University of Kenya"

    def __init__(self, name, course):
        # Instance variables - unique to each object
        self.name = name
        self.course = course

student1 = Student("Peter Kamau", "Computer Science")
student2 = Student("Mary Chebet", "Business Information Technology")

# Accessing the class variable through different objects
print("student1's school:", student1.school_name)
print("student2's school:", student2.school_name)

# Accessing the class variable through the class itself
print("Accessing directly through the class:", Student.school_name)

# Changing the class variable through the class affects all objects
Student.school_name = "Cooperative University - Main Campus"
print("\nAfter changing the class variable through the class:")
print("student1's school:", student1.school_name)
print("student2's school:", student2.school_name)

# Note: changing it via one specific object (e.g. student1.school_name = "X")
# would only create a new instance variable for student1, and would NOT
# affect student2 or the class variable itself.

# classes.py
# Demonstrates: creating a class and instantiating multiple objects from it

class Student:
    # The __init__ method runs automatically when a new object is created
    def __init__(self, name, admission_number, course):
        self.name = name
        self.admission_number = admission_number
        self.course = course

    # A method to display the student's information
    def display_info(self):
        print(f"Name: {self.name}, Admission No: {self.admission_number}, Course: {self.course}")


# Creating three Student objects
student1 = Student("Faith Njeri", "CS/2023/010", "Computer Science")
student2 = Student("David Kiptoo", "IT/2023/022", "Information Technology")
student3 = Student("Grace Achieng", "CS/2023/034", "Computer Science")

# Displaying each student's information
print("Student details:")
student1.display_info()
student2.display_info()
student3.display_info()

# Accessing an attribute directly (without the method)
print("\nAccessing an attribute directly:")
print("student1's course is:", student1.course)

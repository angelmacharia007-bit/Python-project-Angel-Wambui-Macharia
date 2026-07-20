# class_methods.py
# Demonstrates: constructor (__init__), instance variables, class variables, and @classmethod

class Student:
    # Class variable - shared by all Student objects
    total_students = 0  # keeps track of how many students have been created

    def __init__(self, name, course):
        # Instance variables - unique to each object
        self.name = name
        self.course = course

        # Every time a new student is created, increase the class variable by 1
        Student.total_students += 1

    def display_info(self):
        print(f"Name: {self.name}, Course: {self.course}")

    # A class method receives the class itself (cls) instead of an instance (self).
    # It is often used to access or modify class-level data.
    @classmethod
    def get_total_students(cls):
        return cls.total_students

    # A class method can also be used as an alternative constructor
    @classmethod
    def from_string(cls, student_string):
        """Creates a Student object from a comma-separated string, e.g. 'Name,Course'."""
        name, course = student_string.split(",")
        return cls(name.strip(), course.strip())


# Creating student objects using the normal constructor
student1 = Student("Kevin Otieno", "Computer Science")
student2 = Student("Linet Wambui", "Information Technology")

# Creating a student object using the class method (alternative constructor)
student3 = Student.from_string("Sarah Muthoni, Data Science")

# Displaying info
student1.display_info()
student2.display_info()
student3.display_info()

# Demonstrating the class method that reports total students
print("\nTotal students created:", Student.get_total_students())

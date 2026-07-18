#class variables: Shared among all instances of a class
#defined outside the constructor
#allow you to share data aamong all objects created from that class

class Student:
    #class varibale: every object will access it
    class_year = 2025
    num_students = 0
    def __init__(self, name, age): #self refers to currently working object
        self.name = name #instance variable
        self.age = age  #instance variable
        Student.num_students += 1

student1 = Student("Muhammad Idrees", 23)
student2  = Student("Muhammad Adeel", 23)
student3  = Student("Muhammad Hamza", 21)
student4  = Student("Muhammad Hamza Niazi", 19)
print(student1.name)
print(student1.age)

print(student2.name)
print(student2.age)

# print(student1.class_year)
# print(student2.class_year)

print(Student.class_year)
print(Student.num_students)

print(f"My graduating class of {Student.class_year} has {Student.num_students}.")
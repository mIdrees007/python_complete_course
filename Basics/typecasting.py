#str(), int(), float(), bool() are the built-in functions in Python that are used for typecasting. Typecasting is the process of converting one data type to another data type.

name = "Muhammad Idrees"

age = 25
gpa = 3.5
is_student = True

print(type(name))

gpa = int(gpa)
print(gpa)

age = float(age)
print(age)

age = str(age)
print(type(age))
age += "1"
print(age)

name = bool(name)
print(name)
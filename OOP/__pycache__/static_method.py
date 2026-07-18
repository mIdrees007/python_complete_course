#static method: A method that belong to a class rather than any object from that class instance
#Instance method: Best for the operations on instances of the class object
#static method best for utility functions that do not need access to class data


class Employee:

    def __init__(self, name, position):
        self.name = name
        self.position = position

    #instance method;we access the object then we call instance method
    def get_info(self):
        return f"{self.name}={self.position}"
    
    @staticmethod #not a function of the object
    #it belongs to a class
    def is_valid_position(position):
        valid_positions = ["Manager", "Cook", "Cashier", "Janitor"]
        return position in valid_positions
    
employee1 = Employee("Muhammad Idrees", "Manager")
employee2 = Employee("Muhammad Mujeeb","Cook")
employee3 = Employee("Muhammad Arslan", "Cashier")

print("__________________________________________________________")
print(employee1.get_info())
print("__________________________________________________________")

print(employee2.get_info())

print("__________________________________________________________")
print(employee3.get_info())
print(Employee.is_valid_position("Rokc"))

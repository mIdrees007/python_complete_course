#OBJECT: A "bundle" of related attributes (Variables) and methods functions.
# example: phone, book, cup, a class needed to create objects

#class : (blueprint) used to design th estructure and layout of an object
#methods:actions that object can perform

from all_classes import Car
car1 = Car("Mustang", "2024", "Red", False)
#object. attribute access operator
car2 = Car("Corvette", 2025, "Blue", True)
car3 = Car("Charger", 2026, "Yellow", True)

# print(car1.model)    
# print(car2.for_sale)
# print(car3.year)

car1.drive()
car1.stop

car2.drive()
car2.stop()

car3.drive()
car3.stop()


car1.describe()
car2.describe()
car3.describe()
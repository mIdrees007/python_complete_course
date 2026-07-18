#Allows a class to inherit attributes and methods from another class
#helps with code reusability and extensibility
#class child(Parent)

class Animal:
    
    def __init__(self, name):
        self.name = name
        self.is_alive = True
    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping.")

class Dog(Animal):
    def speak(self):
        print("WOOF!")
class Cat(Animal):
    def speak(self):
        print("Meow!")
class Mouse(Animal):
    def speak(self):
        print("Squeek!")


dog = Dog("Scooby")
cat = Cat("Grafied")
mouse = Mouse("Mickey")

print(dog.name)
print(dog.is_alive)
dog.sleep()
dog.eat()
dog.speak()

print(cat.name)
print(cat.is_alive)
cat.sleep()
cat.eat
cat.speak()


print(mouse.name)
print(mouse.is_alive)
mouse.eat()
mouse.sleep()
mouse.speak()
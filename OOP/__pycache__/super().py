#super: Function used in a child class to call methods from a parent class (Super class)
#allows us to extend the functionality of the inherited methods


class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled
    
    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")
class Circle(Shape):

    def __init__(self, color, is_filled, radious):
        super().__init__(color, is_filled)
        self.radious = radious

    def describe(self):
        print("_______________________________________________________")
        super().describe() 
        print(f"It is a circle with an area of {3.14 * pow(self.radious, 2)}cm^2")
          
        print("_______________________________________________________") 

class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width

    def describe(self):
        print("_______________________________________________________")
        super().describe() 
        print(f"It is a Square with an area of {pow(self.width, 2)}cm^2")
          
        print("_______________________________________________________") 

class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height
    def describe(self):
        print("_______________________________________________________")
        super().describe() 
        print(f"It is a Triangle with an area of {self.width * self.height}cm^2")
          
        print("_______________________________________________________") 
    

    

circle = Circle(color="red", is_filled=True, radious=5)
print("_______________________________________________________")
print("__________Circle____________________")
print(circle.color)
print(circle.is_filled)
print(f"{circle.radious}cm")
circle.describe()
print("______________________________________________________")
print("_____Square_____")
square = Square(color="blue", is_filled=False, width=6)
print(square.color)
print(square.is_filled)
print(f"{square.width}cm")
square.describe()
print("_________________________________________________________")


print("______________________________________________________")
print("_____Triangle_____")
triangle = Triangle(color="yellow", is_filled=True, width=6, height=8)
print(triangle.color)
print(triangle.is_filled)
print(f"{triangle.width}cm")
print(f"{triangle.height}cm")
triangle.describe()

print("_________________________________________________________")
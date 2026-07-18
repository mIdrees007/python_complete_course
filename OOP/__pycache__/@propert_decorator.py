#property= Decorator used to define a method as a property it can be accessed like an attribute
#BENEFIT: ADD additional logic when, read write, or delete 
#Gives you getter, setter, and deleter method


class Rectngle:

    def __init__(self, width, height):
        self._width = width #can not access directly outside the class
        self._height = height #can not access directly outside the class
    #when use property method: set attributes to be private
    @property
    def width(self):
        return f"{self._width:.1f}cm"
        
    @property
    def height(self):
        return f"{self._height:.1f}cm"
    
    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
            return
        else:
            print(f"width {new_width} is less than 0.")
        
    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
            
        else:
            print(f"Height {new_height} is less than 0.")

    @width.deleter
    def width(self):
        del self._width
        print("__________________________________________________")
        print(f"Width has been deleted")     
        print("___________________________________________________")

    @height.deleter
    def height(self):
        del self._height
        print("____________________________________________________")
        print(f"Height has been deleted")
        print("_____________________________________________________")


rectangle = Rectngle(3, 5)
print("______________________________________________________")
print(f"width: {rectangle.width}")

print("______________________________________________________")
print(f"height: {rectangle.height}")

print("_____________Width and Height Setter Function_____________________")
print("______________________________________________________")
rectangle.width= -45
print(f"width: {rectangle.width}")
rectangle.height = -56
print("______________________________________________________")
print(f"height: {rectangle.height}")

print("______________________________________________________")
print("____________DELETE WIDTH AND HEIGHT___________________")
del rectangle.width
del rectangle.height


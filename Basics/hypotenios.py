import math 
a = float(input("Enter the length of the first side: "))
b = float(input("Enter the length of the second side: "))
c = pow(a, 2) + pow(b, 2)
hypotenuse = math.sqrt(c)
print(f"The length of the hypotenuse is: {hypotenuse:.2f}")
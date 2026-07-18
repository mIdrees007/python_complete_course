import math
x = 9.1
print(math.pi)
print(math.sqrt(16))
print(f"{math.e:.2f}")
print(math.ceil(x))
print(math.floor(x))    

radius = float(input("Enter the radius of the circle: "))
area = math.pi * pow(radius, 2) 
print(f"The area of the circle is: {area:.2f}")
print(f"The area of the circle is: {round(area,4)}cm")

x = 3.14
y = -4
z = 5

result = round(x) + abs(y) + z
print(result)


power = pow(result, 2)

print(max(power, result, x, y, z)) # Calculate the square of the result
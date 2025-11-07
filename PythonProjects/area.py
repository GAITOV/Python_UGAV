import math
length = input("Enter the length of the rectangle/square: ")
width = input("Enter the width of the rectangle/square: ")
area = float(length) * float(width)
shape= ("square" if length == width else "rectangle")
print(f"The area of the {shape} is: {round(area)}")
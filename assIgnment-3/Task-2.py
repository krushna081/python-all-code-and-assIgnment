

import math

num = float(input("Enter a number: "))

if num > 0:
    print("Square root:", math.sqrt(num))
    print("Logarithm:", math.log(num))
    print("Sine:", math.sin(num))
else:
    print("Please enter a positive number for square root and logarithm.")
"""
Assignment 14
Challenge: Handle negative exponents efficiently.

====================================
Description: Develop a function named power that takes two integers, base and exponent, as input and returns base raised to the power of exponent.
"""

import math
base = int(input("Enter the base:"))
exponent = int(input("enter the exponent:"))
#Devloped the function named Power
# Calculate 2 raised to the power of 3

Power = math.pow(base, exponent)
print("Power of exponent = ", Power)
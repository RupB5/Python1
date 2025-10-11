# Input: Prompt the user to enter the coordinates of two points in a 2D plane (x1, y1) and (x2, y2).
# Processing: Calculate the distance between the two points using the distance formula: Distance = sqrt((x2 - x1)^2 + (y2 - y1)^2).
# Output: Display the calculated distance between the two points.


import math
#Input 2D Plane

x1 = float(input("X1:"))
y1 = float(input("Y1:"))
x2 = float(input("X2:"))
y2 = float(input("Y2:"))
# convert the values to numbers/float
Distance = float(math.sqrt(math.pow(x2 - x1,2) + math.pow(y2 - y1,2)))



#output

print("your Distance is: ", Distance)
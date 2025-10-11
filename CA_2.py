"""Assignment 2
Challenge: Implement error handling to ensure that the length and width entered by the user are positive numbers.

=================================
Input: Ask the user to enter the length and width of a rectangle.
Processing: Calculate the area of the rectangle using the formula: Area = Length * Width.
Output: Display the calculated area of the rectangle."""

#input section below
Length = float(input("Enter the length of rectangle:"))
Width = float(input("enter the width of rectangle:"))


#processing
# Area = (Length * Width)
Area_Rectangle = (Length * Width)
#output


print("the calculated area of Rectangle is:" ,Area_Rectangle)
print(f"the calculated area of Rectangle is: {Area_Rectangle}")
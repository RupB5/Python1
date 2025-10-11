"""Assignment 12
Challenge: Use nested loop structures to print the pattern efficiently and neatly.
Allow the user to specify the character used for the pattern.

=========================================
Description: Develop a program that prompts the user to enter the number of rows for a pattern and then prints a pattern of asterisks (*)
 in the form of a right triangle.
"""

# define a user defined function to
# print star pattern
def star_patterns(n):
    space = 2 * n - 2
    for i in range(0, n):
        #print(n, space)
        for j in range(0, space):
            print(" ",end="")
        space = space - 1
        for j in range(0, i + 1):
            #print(i)
            print("*", end=" ")
        print()

# Input number of star rows
n = int(input("Enter number of Rows in Star Pattern:"))
# call the function to print the star pattern
star_patterns(n)

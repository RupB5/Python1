#Input: Ask the user to enter their marks for three subjects.
#Processing: Calculate the average of the marks. Determine the grade based on the average:
#90 and above: A
#80-89: B
#70-79: C
#60-69: D
#Below 60: F
#Output: Display the calculated grade.
from pickletools import string1

# ask the user to enter their marks for three subjects

#subject_input = input ("please enter your subject:")
#grade_input = input ("please enter your grade:")
#check if the input is a number and is not empty response/string

p = input("enter grade for subject Python: ")
s = input("enter grade for subject SQL: ")
a = input("enter grade for subject AWS: ")
if p.isdigit() and s.isdigit() and a.isdigit():
    p1 = int(p)
    s1 = int(s)
    a1 = int(a)
    grade = (p1+s1+a1)/3

    # classify the grade below
    if grade >= 90:
        print("letter A")
    elif 80 <= grade < 89:
        print("B")
    elif 70 <= grade < 79:
        print("C")
    elif 60 <= grade < 60:
        print("D")
    else: # if they are below 60
        print("F")

else:
    print("Error: invalid input.Please enter a positive number.")



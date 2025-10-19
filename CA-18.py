"""Assignment 18
Challenge: Ensure that the function works correctly with tuples of different lengths.

=============================================
Description: Create a function called concat_tuples that takes
two tuples as input and returns a new tuple containing all elements from both input tuples."""


# Input: Prompt the user to enter a string)
# Input: user to enter a tuple)

def concat_tuples():
    a = input("Enter elements of tuple1 separated by spaces: ")
    b = input("Enter elements of tuple2 separated by spaces: ")

    mytuple1 = tuple(a.split())
    mytuple2 = tuple(b.split())

    print("tuple 1: ",mytuple1)
    print("tuple 2: ", mytuple2)

    mytuple3 = tuple(list(mytuple1) + list(mytuple2))

    print("Tuple with all elements from both tuples: ",mytuple3)

concat_tuples()
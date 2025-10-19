"""Assignment 17
Challenge: Optimize the function to handle large input lists efficiently.

==============================
Description: Develop a function called find_common_elements that takes two lists as input
and returns a new list containing elements that are common to both input lists.
"""
# Input: user to enter a list)
def find_common_elements():
    a = input("Enter elements of list1 separated by spaces: ")
    b = input("Enter elements of list2 separated by spaces: ")

    list1 = a.split()
    list2 = b.split()

    print("List 1: ",list1)
    print("List 2: ", list2)

    list3 = list(set(list1) & set(list2))

    print("common elements are: ",list3)

find_common_elements()

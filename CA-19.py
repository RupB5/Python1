"""Assignment 19
Challenge: Implement the sorting algorithm without using any built-in sorting functions.

====================================
Description: Develop a function called sort_list that takes
a list of numbers as input and returns a new list containing the same elements sorted in ascending order."""

a = list(map(int, input("Enter elements of list separated by spaces: ").split()))

def sort_list(mylist):

    n = len(mylist)

    for i in range(n):
        for j in range (0, n - i - 1):
            if mylist[j]> mylist[j+1]:
                mylist[j], mylist[j+1] = mylist[j+1], mylist[j]
    return mylist

newlist = sort_list(a)
print("New list: ", newlist)

"""Assignment 15
Challenge: Write the function using recursion.

===================================
Description: Create a function named is_palindrome that takes a string as input and returns True if it is a palindrome, and False otherwise."""


# Input: Prompt the user to enter a string)

string = input("Enter a string: ")



left_character = 0
right_character = len(string) - 1

# Set a palindrome flag to True
# palindrome = True

def is_palindrome(string1, left_character1, right_character1):
    if left_character1 > right_character1:
        return 1

    else:
        if string1[left_character1] != string1[right_character1]:
            return 0
        else:
            left_character1 += 1
            right_character1 -= 1
            return is_palindrome(string1, left_character1, right_character1)

palindrome = is_palindrome(string, left_character, right_character)

if palindrome:

    print(string, "is a palindrome.")
else:
    print(string, "is not a palindrome.")





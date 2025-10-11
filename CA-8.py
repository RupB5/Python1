#Assignment 9

#Challenge: Ensure that the user enters only a single character and handle cases where the input is not a letter.
#=====================================================
#Input: Ask the user to enter a single character.
#Processing: Determine whether the entered character is a vowel (a, e, i, o, u) or a consonant.
#Output: Display whether the entered character is a vowel or a consonant.

# we are asking the user to enter a letter
char_input = input("Please enter a single character:")
# i need to check if the input is exactly one character and is a letter.
if len(char_input) == 1 and char_input.isalpha():
# convert the character that user enter into a lowercase
char = char_input.lower()
# we are ready to check if the result or input is a vowel and consonant
if char in "aeiou":
    print ("the character is a vowel")
else:
    print("the character is a consonant")



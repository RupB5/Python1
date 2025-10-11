"""Assignment 1
Challenge: Handle cases where the user enters non-numeric input for the principal amount, interest rate, or time period, and provide appropriate error messages.

=============================
Input: Prompt the user to enter the principal amount, interest rate (in percentage), and the time period (in years).
Processing: Calculate the simple interest using the formula: Simple Interest = (Principal * Rate * Time) / 100.
Output: Display the calculated simple interest."""
#input section below
Principal = float(input("Enter the principal amount:"))
Rate = float(input("enter the internet rate(in %):"))
Time = float(input("enter the time period (in years):"))
#processing
# simple Interrest = (Principal * Rate * Time) / 100
simple_interest = (Principal * Rate * Time) / 100
#output


#print("the calculated simple interest is:" ,simple_interest)
print(f"The calculated simple interest is : {simple_interest}")


#Challenge: Allow the user to choose from multiple currency pairs and implement appropriate error handling for invalid currency inputs.

#==============================================
#Input: Ask the user to enter an amount in one currency (e.g., USD).
#Processing: Convert the amount to another currency (e.g., EUR) using a fixed exchange rate.
#Output: Display the converted amount in the target currency.


#Input Enter an amount in USD

dollar = float(input ("Enter an amount in USD :"))

# convert the values to another currency EUR and dollar
euro = (dollar*1.5)

#output

print("Your amount in euro is:", euro)
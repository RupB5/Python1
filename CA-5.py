# Challenge: Implement error handling to ensure that the user enters a non-negative number for the time duration.
#
# =======================================================
# Input: Prompt the user to enter a time duration in hours.
# Processing: Convert the time duration to minutes and seconds.
# Output: Display the converted time duration in minutes and seconds.




#Input Time duration

hours = int(input ("Time duration in hours:"))

# convert the values to minutes and seconds
minutes = (hours*60)
seconds = (hours*3600)

#output

print("your Duration in minutes and seconds is :", minutes, seconds)
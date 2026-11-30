# *********** ERROR HANDLING IN PYTHON ***********
# *********** ELSE BLOCK IN ERROR HANDLING ***********

# The else block runs if no error occurs.

# Syntax:
# try:
#     do something/ some lines of code
# except error_name:
#     display something/ do something
# else:
#     display some message/do something


# Example 01).
try:
    print("Initializing.......")
    n = input("Please enter an amount in USD to convert to INR: ")
    x = int(n)
    usd_value = 92.53

    result = f"{x}USD = {x*usd_value}INR.!"
    print("\n__________Result__________")
    print(result)
except ValueError as e:
    print("Some error occurred",e)
else:
    print("No error occurs. code run successful.!")

# Output (when a valid integer like 10 is entered):
# Initializing.......
#
# __________Result__________
# 10 USD = 925.30 INR
# No error occurred. Code ran successfully.!
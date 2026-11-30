# *********** ERROR HANDLING IN PYTHON ***********
# *********** HANDLING SPECIFIC ERRORS ***********

# We can also catch specific error types.

# Syntax:
# try:
#     some lines of code.
# except specific_error_name:
#     print something/do something.


# Example 01).
try:
    n = int(input("Please enter number for print its square: "))
    result = f"Square of {n} is: {n*n}"
    print(result)
except ValueError:
    print("Please enter a valid input.!")

# Output:
# If the user enters an integer value then it returns the square of entered integer.
# otherwise, it runs the except block because of ValueError.


# Example 02).
try:
    x = (12, 4, 0, 47, "abc")
    print(x[10])
except IndexError:
    print("Entered index does not exist.")
# Output:
# Entered index is not exist. (because of IndexError)
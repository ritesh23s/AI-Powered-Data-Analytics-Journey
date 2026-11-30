# *********** ERROR HANDLING IN PYTHON ***********
# *********** USING PASS KEYWORD ***********

# The pass statement can be used when we want to ignore a specific error
# silently without stopping the program or printing an error message.

# Syntax:
# try:
#     # do something / some lines of code
# except error_name:
#     pass


# Example 01:
try:
    x = int("abc")
except ValueError:
    pass


# Output:
# It runs smoothly without raising any error.
    # Here: Since int("abc") raises a ValueError, 'x' is not assigned a value,
            # and the program continues smoothly without crashing.
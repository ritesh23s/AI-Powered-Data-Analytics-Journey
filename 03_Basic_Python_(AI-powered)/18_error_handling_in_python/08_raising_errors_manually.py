# *********** ERROR HANDLING IN PYTHON ***********
# *********** RAISING ERRORS MANUALLY ***********

# We can also raise an error manually using the 'raise' keyword.

# When 'raise' executes, it stops normal flow immediately and throws the error.

# Syntax:
# raise ErrorName("Error message...")

# Example:
age = -4
if age < 0:
    raise ValueError("Age cannot be negative.")
    # print("This line will not run because 'raise' stops execution here.")
else:
    print(f"Your entered age is: {age}")

# Output (when age = -4):
# ValueError: Age cannot be negative.
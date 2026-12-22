# *************** REPLACE() STRING METHOD ***************
# replace(): It is used to replace a part of a string with another string.

# syntax:
# variable_name.replace("old_value", "new_value")

# Example:
# 01).
text = "I like Java"

after_replace = text.replace("Java", "Python")

print("Original String:", text)
print("Replaced String:", after_replace)

# Here if print the text variable then, we get original value of the text variable.
print(text)

# Note:
# The replace() method returns a new string.
# It does not modify the original string because strings are immutable.


# If given value is not found in string then it return complete string
not_found = text.replace("Shubh", "Python")
print("Not found value:", not_found)
# Output: Not found value: I like Java
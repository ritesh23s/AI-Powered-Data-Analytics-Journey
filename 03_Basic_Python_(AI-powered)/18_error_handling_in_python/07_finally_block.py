# *********** ERROR HANDLING IN PYTHON ***********
# *********** FINALLY BLOCK ***********
# The finally block always runs, whether an error occurs or not.

# It is specially used for when a function has a return statement inside the try 
# and except block.

# Syntax:
# try:
#     do something/ some lines of code
# except error_name:
#     display something/ do something
# finally:
#     return a function/display some message/do something

# Example:
try:
    with open("data.txt", "r") as f:
        data = f.read()
        print(data)
except FileNotFoundError as e:
    print("File does not exist.", e)
finally:
    print("Code execution finished with the help of finally block, inside the finally block.")

# Output:
# File does not exist. [Errno 2] No such file or directory: 'data.txt'
# Code execution finished with the help of finally block, inside the finally block.
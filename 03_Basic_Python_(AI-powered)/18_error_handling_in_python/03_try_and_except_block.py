# *********** ERROR HANDLING IN PYTHON ***********
# *********** TRY AND EXCEPT BLOCK ***********

# Code that may cause an error is placed inside the try block.

# If an error occurs, the code inside except runs.

# Syntax:
# try:
    # block or code that may cause an error
# except:
    # writing discription for errors.


# Example 01:
file_path = "03_Basic_Python_(AI-powered)/18_error_handling_in_python/file_01.txt"
data = None
try:
    with open(file_path, "r") as f:
      data =  f.read()
except:
    print("file does not exist.")

print(data)

# Output:
# Display the file_01.txt content.



# Example 02:
try:
    print("Initializing....")
    num = int(input("Please enter number calculate factorial: "))
    fact = 1
    for i in range(1, num+1):
      fact *= i

    print(f"Factorial of {num}: {fact}")
    print("Thank you!....")
except:
    print("Please enter valid number.!")



# Example 03:
n = input("Please enter your number for print table: ")

try:
    for i in range(1,11):
       print(f"{int(n)} X {i} = {i*int(n)}")
    print("Table printed...")
except:
   print("Some error occured...")

print("Program ended....")



# ***********************************************************************
# We can also show in execution what type of error occurred.
# Example 04:

def calculate(a, b, opr):
    
   try:
       num1 = int(a)
       num2 = int(b)
       match (opr):
                   case "+":
                       print(f"{num1} + {num2}: {num1 + num2}")
                   case "-":
                       print(f"{num1} - {num2}: {num1 - num2}")
                   case "*":
                       print(f"{num1} * {num2}: {num1 * num2}")
                   case "/":
                     print(f"{num1} / {num2}: {num1 / num2}")
                   case _:
                       print("Invalid operation")
                  
   except Exception as error:
       print("Error occured as:", error)


operation = input("Please enter operation (+, -. *, -, /): ")
a = input("Please enter your first number: ")
b = input("Please enter your second number: ")

calculate(a, b, operation)
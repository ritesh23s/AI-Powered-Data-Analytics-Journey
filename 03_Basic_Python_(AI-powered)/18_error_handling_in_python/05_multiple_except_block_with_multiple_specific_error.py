# *********** ERROR HANDLING IN PYTHON ***********
# *********** MULTIPLE EXCEPT BLOCK WITH MULTIPLE SPECIFIC ERROR ***********

# We can handle different errors with the help of multiple except block and
# multiple specific error.

# Syntax:
# try:
#     some lines of code.
# except specific_error_name1:
#     print something/do something.    
# except specific_error_name2:
#     print something/do something.    
# except specific_error_name3:
#     print something/do something.    


# Example 01).
try:
    x = int(input("Please enter your first number: "))
    y = int(input("Please enter your second number: "))

    result = f"Sum of {x} and {y}: {x+y} \nSubtraction of {x} and {y}: {x-y} \nMultiplication of {x} and {y}: {x*y} \nDivision of {x} and {y}: {x/y}"
    print("\n_________Result________")
    print(result)

    print("\nInitializing.......")
    lst = ["Shubham Yadav", 2026, 31, 5, 2002]
    idx = int(input("Please enter index to display element of list: "))

    print(lst[idx])
except ValueError:
    print("Please enter valid input.")
except ZeroDivisionError:
    print("Division by zero is not allowed.")
except IndexError:
    print("Please enter valid index for display list element.")



# Example 02).
try:
    std = {
        "name": "Shubham",
        "course": "Btech CSE",
        "university": "mpu",
        "enrollment": "MPU23102F02563",
    }
    key = input("Please enter key to get student details (name, course, university, enrollment): ")
    print("\n--- Student Detail ---")
    print(f"{key}: {std[key]}")

    
    print("\n--- Name & Age Combination ---")
    name = input("Please enter your name: ")
    age = int(input("Please enter your age (between 18 to 60): "))
    name_and_age = name + age
    print(name_and_age)

    
    print("\n--- File Reader ---")
    file_name = input("Please enter file name (without .txt): ")
    file_path = file_name + ".txt"
    with open(file_path, "r") as f:
        data = f.read()
    print(data)

except KeyError:
    print(f"KeyError: Your entered key '{key}' does not exist in student details.")
except TypeError as e:
    print("TypeError occurred as:", e)
except ValueError:
    print("ValueError: Please enter a valid integer for age.")
except FileNotFoundError:
    print("FileNotFoundError: Your file does not exist in the folder.")
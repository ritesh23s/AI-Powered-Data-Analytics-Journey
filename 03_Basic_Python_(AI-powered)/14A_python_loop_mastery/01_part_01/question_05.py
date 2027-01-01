# Q5. Print the multiplication table of a number
# entered by the user, from 1 to 10.

# Sample Input:
# Enter a number: 7

# Expected Output:
# 7 x 1 = 7
# 7 x 2 = 14
# 7 x 3 = 21
# .
# .
# .
# 7 x 9 = 63
# 7 x 10 = 70

# Conditions:
# 1. Take an integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Follow the exact output format shown above.

# Solution 01: Using for loop
n = int(input("Please enter a number to print table: "))

for i in range(1, 11):
    print(f"{n} x {i} = {n*i}")

# Solution 02: Using while loop
i = 1
while i <= 10:
    print(f"{n} x {i} = {n*i}")
    i += 1
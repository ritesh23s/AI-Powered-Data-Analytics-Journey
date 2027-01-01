# Q7. Find the sum of all even numbers from 1 to N,
# where N is entered by the user.

# Sample Input:
# Enter a number: 10

# Expected Output:
# Sum of even numbers = 30

# Explanation:
# 2 + 4 + 6 + 8 + 10 = 30

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Do not use the built-in sum() function.
# 5. Do not use any mathematical formula.
# 6. Do not use any conditional statements (if-else).

# Solution 01: Using for loop
n = int(input("Enter a number: "))
EvenSum_forloop = 0
for i in range(2, n+1, 2):
    EvenSum_forloop += i
print(f"Sum of even numbers = {EvenSum_forloop}")

# Solution 02: Using while loop
num = int(input("Enter a number: "))
EvenSum_whileloop = 0

i = 2
while i <= num:
    EvenSum_whileloop += i
    i += 2
print(f"Sum of even numbers = {EvenSum_whileloop}")
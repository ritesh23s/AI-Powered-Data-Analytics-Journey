# Q8. Find the sum of all odd numbers from 1 to N
# (both 1 and N inclusive), where N is entered by the user.

# Sample Input:
# Enter a number: 11

# Expected Output:
# Sum of odd numbers = 36

# Explanation:
# 1 + 3 + 5 + 7 + 9 + 11 = 36

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Do not use the built-in sum() function.
# 5. Do not use any mathematical formula.
# 6. Do not use any conditional statements (if-else).

# Solution 01: Using for loop
n = int(input("Enter a number: "))
odd_sum_forloop = 0

for i in range(1, n+1, 2):
    odd_sum_forloop += i
print(f"Sum of odd numbers = {odd_sum_forloop}")

# Solution 02: Using while loop
num = int(input("Enter a number: "))
odd_sum_whileloop = 0
i = 1
while i <= num:
    odd_sum_whileloop += i
    i += 2
print(f"Sum of odd numbers = {odd_sum_whileloop}")
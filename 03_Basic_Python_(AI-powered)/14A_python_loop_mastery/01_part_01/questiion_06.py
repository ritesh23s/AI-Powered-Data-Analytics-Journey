# Q6. Find the sum of all natural numbers from 1 to N,
# where N is entered by the user.

# Sample Input:
# Enter a number: 10

# Expected Output:
# Sum = 55

# Explanation:
# 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 = 55

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Do not use the built-in sum() function.
# 5. Do not use any mathematical formula.

# Solution 01: Using for loop
n = int(input("Please enter number for calculate the sum: "))
sum_forloop = 0
for i in range(1, n+1):
    sum_forloop += i
print("Sum = ", sum_forloop)

# Solution 02: Using while loop
num = int(input("Enter your number for calculate the sum: "))
i = 1
sum_whileloop = 0

while i <= num:
    sum_whileloop += i
    i += 1
print("Sum = ", sum_whileloop)
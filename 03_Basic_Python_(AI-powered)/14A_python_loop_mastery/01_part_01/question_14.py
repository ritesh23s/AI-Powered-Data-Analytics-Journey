# Q14. Find the count and sum of all numbers from
# 1 to N (both inclusive) that satisfy the following
# conditions.

# Eligibility Rules:
# 1. The number must be divisible by 3 or 4.
# 2. The number must NOT be divisible by both 3 and 4.
# 3. The number must NOT be divisible by 5.
# 4. The number must NOT be divisible by 7.

# Sample Input:
# Enter a number: 50

# Expected Output:
# Count = 12
# Sum = 239

# Explanation:
# Eligible numbers:
# 3, 4, 6, 8, 9, 16, 18, 27, 32, 33, 39, 44

# Examples of excluded numbers:
# 12 -> Divisible by both 3 and 4.
# 15 -> Divisible by 5.
# 21 -> Divisible by 7.
# 24 -> Divisible by both 3 and 4.
# 28 -> Divisible by 7.
# 40 -> Divisible by 5.

# Additional Test Cases:

# Input: 20
# Output:
# Count = 7
# Sum = 64

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Use only one loop per solution.
# 5. Use the continue statement.
# 6. Do not use built-in sum() or counting functions.
# 7. Do not use any direct mathematical formula.
# 8. Do not use lists, tuples, sets or dictionaries.

# Solution 01: Using for loop
n = int(input("Enter a number: "))

divBy3_4_forloop = 0
sumOfAll_forloop = 0

for i in range(1, n+1):
    if i%3 == 0 and i%4 == 0:
        continue
    elif i%5 == 0 or i%7 == 0:
        continue
    elif i%3 == 0 or i%4 == 0:
        divBy3_4_forloop += 1
        sumOfAll_forloop += i

print(f"Count = {divBy3_4_forloop}")
print(f"Sum = {sumOfAll_forloop}")


# Solution 02: Using while loop

num = int(input("Enter a number: "))

divBy3_4_whileloop = 0
sumOfAll_whileloop = 0

i = 1
while i <= num:
    if i%3 == 0 and i%4 == 0:
        i += 1
        continue
    elif i%5 == 0 or i%7 == 0:
        i += 1
        continue
    elif i%3 == 0 or i%4 == 0:
        divBy3_4_whileloop += 1
        sumOfAll_whileloop += i
    i += 1

print(f"Count = {divBy3_4_whileloop}")
print(f"Sum = {sumOfAll_whileloop}")
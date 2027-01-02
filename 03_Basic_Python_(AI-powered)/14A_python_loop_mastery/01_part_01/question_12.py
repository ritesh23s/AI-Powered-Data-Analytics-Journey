# Q12. Find the count and sum of all numbers that are
# divisible by 3 but not divisible by 5, from 1 to N
# (both inclusive).

# Sample Input:
# Enter a number: 30

# Expected Output:
# Count = 8
# Sum = 120

# Explanation:
# Eligible numbers: 3, 6, 9, 12, 18, 21, 24, 27
# Count = 8
# Sum = 3 + 6 + 9 + 12 + 18 + 21 + 24 + 27 = 120

# Note:
# 15 and 30 are excluded because they are also
# divisible by 5.

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Use only one loop per solution.
# 5. Do not use built-in sum() or counting functions.
# 6. Do not use any direct mathematical formula.

# Solution 01: Using for loop
n = int(input("Enter number: "))

divby3_forloop = 0
sumofAll_forloop = 0

for i in range(1, n+1):
    if i%5 == 0:
        continue
    elif i%3 == 0:
        divby3_forloop += 1
        sumofAll_forloop += i

print(f"Count = {divby3_forloop}")
print(f"Sum = {sumofAll_forloop}")


# Solution 02: Using while loop

num = int(input("Enter number: "))

divby3_whileloop = 0
sumofAll_whileloop = 0

i = 1
while i <= num:
    if i%5 == 0:
        i += 1
        continue
    elif i%3 == 0:
        sumofAll_whileloop += i
        divby3_whileloop += 1
    i += 1

print(f"Count = {divby3_whileloop}")
print(f"Sum = {sumofAll_whileloop}")
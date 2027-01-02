# Q13. Find the count and sum of all numbers that are
# divisible by 4 or 6 but not divisible by 5,
# from 1 to N (both inclusive).

# Sample Input:
# Enter a number: 30

# Expected Output:
# Count = 8
# Sum = 118

# Explanation:
# Eligible numbers: 4, 6, 8, 12, 16, 18, 24, 28
# Count = 8
# Sum = 4 + 6 + 8 + 12 + 16 + 18 + 24 + 28 = 116

# Note:
# 1. Numbers divisible by 5 must be excluded.
# 2. Numbers divisible by both 4 and 6 must be
#    counted only once.
# 3. Correction: The expected sum is 116.

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Use only one loop per solution.
# 5. Do not use built-in sum() or counting functions.
# 6. Do not use any direct mathematical formula.
# 7. Use the continue statement.

# Solution 01: Using for loop
n = int(input("Enter a number: "))

divBy4_6_forloop = 0
SumOfAll_forloop = 0

for i in range(1, n+1):
    if i%5 == 0:
        continue
    elif i%4 == 0 or i%6 == 0:
        divBy4_6_forloop += 1
        SumOfAll_forloop += i

print(f"Count = {divBy4_6_forloop}")
print(f"Sum = {SumOfAll_forloop}")


# Solution 02: Using while loop

num = int(input("Enter a number: "))

divBy4_6_whileloop = 0
SumOfAll_whileloop = 0

i = 1
while i <= num:
    if i%5 == 0:
        i += 1
        continue
    elif i%4 == 0 or i%6 == 0:
        divBy4_6_whileloop += 1
        SumOfAll_whileloop += i
    i += 1

print(f"Count = {divBy4_6_whileloop}")
print(f"Sum = {SumOfAll_whileloop}")

# Q11. Count how many numbers are divisible by 3
# and how many numbers are divisible by 5 separately
# from 1 to N (both inclusive).

# Sample Input:
# Enter a number: 30

# Expected Output:
# Numbers divisible by 3 = 10
# Numbers divisible by 5 = 6

# Explanation:
# Divisible by 3: 3, 6, 9, 12, 15, 18, 21, 24, 27, 30
# Divisible by 5: 5, 10, 15, 20, 25, 30

# Note:
# If a number is divisible by both 3 and 5,
# it must be counted in both categories.

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Use only one loop per solution.
# 5. Do not use any built-in counting function.
# 6. Do not use any direct mathematical formula.

# Solution 01: Using for loop
n = int(input("Enter number: "))

divBy3_forloop = 0
divBy5_forloop = 0

for i in range(1, n+1):
    if i%5 == 0 and i%3 == 0:
        divBy3_forloop += 1
        divBy5_forloop += 1
    elif i%3 == 0:
        divBy3_forloop += 1
    elif i%5 == 0:
        divBy5_forloop += 1

# This is optimized version 
# for i in range(1, n+1):
#     if i%3 == 0:
#         divBy3_forloop += 1
#     if i%5 == 0:
#         divBy5_forloop += 1


print("Numbers divisible by 3 = ", divBy3_forloop)
print("Numbers divisible by 5 = ", divBy5_forloop)

# Solution 02: Using while loop

num = int(input("Enter number: "))

divBy3_whileloop = 0
divBy5_whileloop = 0

i = 1
while i <= num:
    if i%3 == 0 and i%5 == 0:
        divBy3_whileloop += 1
        divBy5_whileloop += 1
    elif i%5 == 0:
        divBy5_whileloop += 1
    elif i%3 == 0:
        divBy3_whileloop += 1
    
    i += 1

print("Numbers divisible by 3 = ", divBy3_whileloop)
print("Numbers divisible by 5 = ", divBy5_whileloop)
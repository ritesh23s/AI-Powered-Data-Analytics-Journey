# Q9. Find the factorial of a number N entered by the user.

# Sample Input:
# Enter a number: 5

# Expected Output:
# Factorial of 5 = 120

# Explanation:
# 5! = 5 x 4 x 3 x 2 x 1 = 120

# Additional Test Cases:
# Input: 0
# Output: Factorial of 0 = 1

# Input: 1
# Output: Factorial of 1 = 1

# Conditions:
# 1. Take a non-negative integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Do not use the math.factorial() function.
# 5. Do not use recursion.
# 6. Your solution must also handle 0 correctly.

# Solution 01: Using for loop
n = int(input("Enter a number: "))
fact_forloop = 1

for i in range(1, n+1):
    fact_forloop *= i
print(f"Factorial of {n} = {fact_forloop}")


# Solution 02: Using while loop
num = int(input("Enter a number: "))

fact_whileloop = 1
i = 1
while i  <= num:
    fact_whileloop *= i
    i += 1

print(f"Factorial of {num} = {fact_whileloop}")
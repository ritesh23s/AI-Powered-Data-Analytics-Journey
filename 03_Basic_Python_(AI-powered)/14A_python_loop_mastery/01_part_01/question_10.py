# Q10. Find the sum of all even numbers and odd numbers
# separately from 1 to N (both inclusive), where N is
# entered by the user.

# Sample Input:
# Enter a number: 10

# Expected Output:
# Sum of even numbers = 30
# Sum of odd numbers = 25

# Explanation:
# Even Sum = 2 + 4 + 6 + 8 + 10 = 30
# Odd Sum  = 1 + 3 + 5 + 7 + 9 = 25

# Conditions:
# 1. Take a positive integer input from the user.
# 2. Solve using a for loop.
# 3. Solve using a while loop.
# 4. Use only one loop per solution.
# 5. Use conditional statements (if-else) inside the loop.
# 6. Do not use the built-in sum() function.
# 7. Do not use any mathematical formula.

# Solution 01: Using for loop
n = int(input("Enter a number: "))

even_sum_forloop = 0
odd_sum_forloop = 0 

for i in range(1, n+1):
    if i%2 == 0:
        even_sum_forloop += i
    else:
        odd_sum_forloop += i

print(f"Sum of even numbers = {even_sum_forloop}")
print(f"Sum of odd numbers = {odd_sum_forloop}")


# Solution 02: Using while loop
num = int(input("Enter a number: "))

even_sum_whileloop = 0
odd_sum_whileloop = 0

i = 1
while i <= num:
    if i%2 == 0:
        even_sum_whileloop += i
    else:
        odd_sum_whileloop += i
    i += 1
print(f"Sum of even numbers = {even_sum_whileloop}")
print(f"Sum of odd numbers = {odd_sum_whileloop}")
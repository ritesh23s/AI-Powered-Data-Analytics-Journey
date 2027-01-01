# Q4. Print all odd numbers from 50 to 1 in reverse order.

# Expected Output:
# 49
# 47
# 45
# .
# .
# .
# 3
# 1

# Conditions:
# 1. Solve using a for loop.
# 2. Solve using a while loop.
# 3. Do not use any conditional statements (if-else).

# Solution 01: Using for loop
for i in range(49, 0, -2):
    print(i)

# Solution 02: Using while loop
i = 49
while i >= 0:
    print(i)
    i -= 2

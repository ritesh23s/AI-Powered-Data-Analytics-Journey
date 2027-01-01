# Q3. Print all even numbers from 1 to 50.

# Expected Output:
# 2
# 4
# 6
# .
# .
# .
# 48
# 50

# Conditions:
# 1. Solve using a for loop.
# 2. Solve using a while loop.
# 3. Do not use any conditional statements (if-else).

# Solution 01: Using for loop

for i in range(2, 51, 2):
    print(i)

# Solution 02: Using while loop

i = 2
while i <= 50:
    print(i)
    i += 2
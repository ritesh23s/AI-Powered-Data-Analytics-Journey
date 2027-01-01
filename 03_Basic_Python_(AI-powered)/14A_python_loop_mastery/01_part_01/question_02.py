# Q2. Print numbers from 10 to 1 in reverse order.

# Expected Output:
# 10
# 9
# .
# .
# .
# 2
# 1

# Conditions:
# 1. Solve using a for loop.
# 2. Solve using a while loop.

# Solution 01: Using for loop
for i in range(10, 0, -1):
    print(i)


# Solution 02: Using while loop
i = 10
while i >= 1:
    print(i)
    i -= 1
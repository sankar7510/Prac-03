"""
CP1404/CP5632 - Practical
Random Numbers
"""

import random

# Line 1
print(random.randint(5, 20))  # produces a random integer between 5 and 20 inclusive
# Smallest possible: 5
# Largest possible: 20

# Line 2
print(random.randrange(3, 10, 2))  # produces a random number from 3 up to but not including 10, in steps of 2
# Possible numbers: 3, 5, 7, 9
# Smallest possible: 3
# Largest possible: 9
# Could line 2 have produced a 4? No, because 4 is not in the step sequence (3, 5, 7, 9)

# Line 3
print(random.uniform(2.5, 5.5))  # produces a random floating-point number between 2.5 and 5.5
# Smallest possible: close to 2.5
# Largest possible: close to 5.5

# Random number between 1 and 100 inclusive:
print(random.randint(1, 100))

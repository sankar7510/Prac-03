"""
CP1404/CP5632 - Practical
Answer the following questions:
1. When will a ValueError occur?
A ValueError occurs when the user inputs something that cannot be converted to an integer using int().
2. When will a ZeroDivisionError occur?
A ZeroDivisionError happens when the denominator entered by the user is 0, because dividing by zero is mathematically undefined.
3. Could you change the code to avoid the possibility of a ZeroDivisionError?
yes.
"""

try:
    numerator = int(input("Enter the numerator: "))
    denominator = int(input("Enter the denominator: "))
    fraction = numerator / denominator
    print(fraction)
except ValueError:
    print("Numerator and denominator must be valid numbers!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
print("Finished.")
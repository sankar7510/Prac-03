"""
CP1404/CP5632 - Practical
Files - Reading and Writing
The appropriate choice of file-reading technique for each of these questions:
read()
readline()
readlines()
for line in file
"""

# 1. Write user's name to name.txt using open() and close()
name = input("Enter your name: ")
out_file = open("name.txt", "w")
print(name, file=out_file)
out_file.close()


# 2. Read name from name.txt and print a greeting
in_file = open("name.txt", "r")
name = in_file.read().strip()
in_file.close()
print(f"Hi {name}!")


# 3. Read the first two numbers from numbers.txt and print their total
with open("numbers.txt", "r") as in_file:
    number1 = int(in_file.readline())
    number2 = int(in_file.readline())
    total = number1 + number2
print(total)


# 4. Calculate and print the total of all numbers in numbers.txt
with open("numbers.txt", "r") as in_file:
    total = 0
    for line in in_file:
        total += int(line)
print(total)

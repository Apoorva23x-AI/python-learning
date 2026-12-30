# Topic: Control Statements
# Control statement: controls the order in which code runs.

# if-elif-else: runs a block based on a condition.
marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")

# Q1: Check whether a number is positive, negative or zero
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# Q2: Check whether a person can vote (age 18 or above)

# Q3: Find the largest of three numbers
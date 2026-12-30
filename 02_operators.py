# Topic: Operators
# Operator: a symbol that performs an operation on values.
# Arithmetic operators: used for maths (+, -, *, /, //, %, **).
# Comparison operators: compare two values and return True or False (==, !=, >, <, >=, <=).
# Logical operators: combine or reverse conditions (and, or, not).
# Assignment operators: assign or update a variable's value (=, +=, -=, *=, /=).

a, b = 10, 3

# Arithmetic operators
print(a + b)    # 13
print(a - b)    # 7
print(a * b)    # 30
print(a / b)    # 3.333... (normal division)
print(a // b)   # 3   (floor division: removes the decimal part here)
print(a % b)    # 1   (remainder)
print(a ** b)   # 1000 (power)

# Comparison operators: the result is True or False
print(a > b)    # True
print(a == b)   # False  (== compares values, = assigns a value)
print(a != b)   # True

# Logical operators
print(a > 5 and b > 5)   # False (both must be true)
print(a > 5 or b > 5)    # True  (at least one must be true)
print(not a > 5)         # False (reverses the result)

# Assignment operators
a += 5          # same as a = a + 5
print(a)        # 15

# Q1: Sum, difference and product of two numbers
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)

# Q2: Check whether a number is even or odd
a = int(input("Enter num: "))
print("Even:", a % 2 == 0)
print("Odd:", a % 2 != 0)

# Q3: Average marks of three subjects
m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
print("Average:", (m1 + m2 + m3) / 3)

# Q4: Convert total seconds into minutes and remaining seconds
total = int(input("Enter total seconds: "))
minutes = total // 60
seconds = total % 60
print("Minutes:", minutes)
print("Seconds:", seconds)

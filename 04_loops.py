# Topic: Loops
# Loop: repeats a block of code.

# for loop: repeats once for each item in a sequence.
for i in range(1, 6):
    print(i)            # 1 2 3 4 5 (6 is not included)

# range(start, stop, step)
for i in range(2, 11, 2):
    print(i)            # 2 4 6 8 10

# while loop: repeats while the condition is True.
count = 1
while count <= 5:
    print(count)
    count += 1          # without this, the loop never stops

# Q1: Print the multiplication table of a number
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

# Q2: Find the sum of numbers from 1 to n
n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print("Sum:", total)

# Q3: Print even numbers from 1 to 20
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# Q4: Print a countdown from 10 to 1 using a while loop
count = 10
while count >= 1:
    print(count)
    count -= 1
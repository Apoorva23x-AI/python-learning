# Topic: Jump Statements
# Jump statement: changes the normal flow of a loop or block.

# break: stops the loop immediately.
for i in range(1, 11):
    if i == 5:
        break
    print(i)            # 1 2 3 4

# continue: skips the current round and moves to the next one.
for i in range(1, 6):
    if i == 3:
        continue
    print(i)            # 1 2 4 5

# pass: does nothing; used as a placeholder.
for i in range(1, 4):
    if i == 2:
        pass
    print(i)            # 1 2 3

# Q1: Print numbers from 1 to 20, skipping multiples of 3
for i in range(1,21):
    if i % 3 == 0:
        continue
    print(i)

# Q2: Keep taking numbers until the user enters 0
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    print("You entered:", num)
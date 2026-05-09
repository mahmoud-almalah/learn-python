# Loops in Python

# --- for loop ---

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

for letter in "Hello":
    print(letter)


# --- while loop ---

count = 1
while count <= 5:
    print(count)
    count += 1


# --- break and continue ---

# break → exits the loop completely
for i in range(1, 10):
    if i == 5:
        break
    print(i)

# continue → skips current iteration
for i in range(1, 10):
    if i % 2 == 0:
        continue
    print(i)


# --- Nested loops ---

for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i} x {j} = {i * j}")
    print("------")


# --- Pattern: Star Pyramid ---

rows = 5
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

# Arrays in Python

# --- List (dynamic array) ---
fruits = ["apple", "banana", "cherry"]
print(fruits)          # Output: ['apple', 'banana', 'cherry']
print(fruits[0])       # Output: apple
print(fruits[1])       # Output: banana
print(fruits[-1])      # Output: cherry (last element)


# --- Modifying list elements ---
fruits[1] = "blueberry"
print(fruits)          # Output: ['apple', 'blueberry', 'cherry']

# --- List methods ---
fruits.append("date")  # Add to end
print(fruits)          # Output: ['apple', 'blueberry', 'cherry', 'date']

fruits.insert(1, "banana")  # Insert at index 1
print(fruits)          # Output: ['apple', 'banana', 'blueberry', 'cherry', 'date']

fruits.remove("blueberry")  # Remove by value
print(fruits)          # Output: ['apple', 'banana', 'cherry', 'date']

fruits.pop()          # Remove last element
print(fruits)          # Output: ['apple', 'banana', 'cherry']

fruits.pop(0)       # Remove element at index 0
print(fruits)      # Output: ['banana', 'cherry']

# --- List slicing ---
numbers = [1, 2, 3, 4, 5]
print(numbers[1:4])   # Output: [2, 3, 4] (from index 1 to 3)
print(numbers[:3])    # Output: [1, 2, 3] (from start to index 2)
print(numbers[2:5])   # Output: [3, 4, 5] (from index 2 to 4)
print(numbers[::2])   # Output: [1, 3, 5] (every 2nd element)
print(numbers[::-1])  # Output: [5, 4, 3, 2, 1] (reverse list)

# --- List comprehension ---
squares = [x**2 for x in range(1, 6)]
print(squares)        # Output: [1, 4, 9, 16, 25]

even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print(even_numbers)   # Output: [2, 4, 6, 8, 10]

# --- Nested lists (2D arrays) ---
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matrix)         # Output: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix[0])      # Output: [1, 2, 3] (first row)
print(matrix[1][2])   # Output: 6 (element in 2nd row, 3rd column)

# --- List of lists (3D arrays) ---
cube = [
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
]

print(cube)          # Output: [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
print(cube[0])       # Output: [[1, 2], [3, 4]] (first layer)
print(cube[1][0])    # Output: [5, 6] (first row of second layer)
print(cube[1][0][1]) # Output: 6 (second element of first row of second layer)

# --- List concatenation and repetition ---
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)      # Output: [1, 2, 3, 4, 5, 6]

repeated = list1 * 3
print(repeated)      # Output: [1, 2, 3, 1, 2, 3, 1, 2, 3]
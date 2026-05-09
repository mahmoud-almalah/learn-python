# Tuples in Python

# --- Creating tuples ---
point = (2, 3)
print(point)          # Output: (2, 3)
print(point[0])       # Output: 2
print(point[1])       # Output: 3   

# --- Single element tuple (note the comma) ---
single_element_tuple = (5,)
print(single_element_tuple)  # Output: (5,)

# --- Tuple unpacking ---
x, y = point
print("x:", x)       # Output: x: 2
print("y:", y)       # Output: y: 3

# --- Tuples are immutable ---
# point[0] = 10  # This will raise a TypeError

# --- Tuple methods ---
coordinates = (1, 2, 3, 4, 5)
print(coordinates.count(2))  # Output: 1 (number of occurrences of 2)
print(coordinates.index(3))  # Output: 2 (index of first occurrence of 3)

# --- Nested tuples ---
nested_tuple = ((1, 2), (3, 4), (5, 6))
print(nested_tuple)          # Output: ((1, 2), (3, 4), (5, 6))
print(nested_tuple[1])       # Output: (3, 4)
print(nested_tuple[1][0])    # Output: 3 (first element of the second tuple)

# --- Tuple unpacking with functions ---
def return_point():
    return "Mahmoud", 30

name, age = return_point()
print("Name:", name)  # Output: Name: Mahmoud
print("Age:", age)    # Output: Age: 30

# --- Using tuples for multiple return values ---
def calculate(a, b):
    sum_result = a + b
    product_result = a * b
    return sum_result, product_result

result_sum, result_product = calculate(5, 3)
print("Sum:", result_sum)          # Output: Sum: 8
print("Product:", result_product)  # Output: Product: 15

# --- Using tuples as dictionary keys ---
location_data = {
    (40.7128, -74.0060): "New York",
    (34.0522, -118.2437): "Los Angeles",
    (41.8781, -87.6298): "Chicago"
}

print(location_data[(40.7128, -74.0060)])  # Output: New York
print(location_data[(34.0522, -118.2437)]) # Output: Los Angeles

# --- Tuple concatenation and repetition ---
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
concatenated_tuple = tuple1 + tuple2
print(concatenated_tuple)  # Output: (1, 2, 3, 4, 5, 6)
repeated_tuple = tuple1 * 3
print(repeated_tuple)      # Output: (1, 2, 3, 1, 2, 3, 1, 2, 3)

# --- Tuple slicing ---
numbers = (10, 20, 30, 40, 50)
print(numbers[1:4])   # Output: (20, 30, 40) (from index 1 to 3)
print(numbers[:3])    # Output: (10, 20, 30) (from start to index 2)
print(numbers[2:])    # Output: (30, 40, 50) (from index 2 to end)
print(numbers[::2])   # Output: (10, 30, 50) (every 2nd element)
print(numbers[::-1])  # Output: (50, 40, 30, 20, 10) (reverse tuple)
# Hash tables in Python
# --- Using dictionaries as hash tables ---
hash_table = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(hash_table["name"])  # Output: Alice
print(hash_table["age"])   # Output: 30

# --- Adding and updating entries ---
hash_table["email"] = "test@gmail.com"
print(hash_table["email"])  # Output: test@gmail.com

hash_table["age"] = 31
print(hash_table["age"])    # Output: 31

# --- Deleting entries ---
del hash_table["city"]
print(hash_table)  # Output: {'name': 'Alice', 'age': 31, 'email': 'test@gmail.com'}

# --- Checking for keys ---
print("name" in hash_table)  # Output: True
print("city" in hash_table)  # Output: False

# --- Iterating over hash table ---
for key in hash_table:
    print(key, ":", hash_table[key])
# Output:
# name : Alice
# age : 31

# --- Using get() method to avoid KeyError ---
print(hash_table.get("name"))  # Output: Alice
print(hash_table.get("city", "Not found"))  # Output: Not found

# --- Hash table methods ---
print(hash_table.keys())   # Output: dict_keys(['name', 'age', 'email'])
print(hash_table.values()) # Output: dict_values(['Alice', 31, 'test@gmail.com'])
print(hash_table.items())  # Output: dict_items([('name', 'Alice'), ('age', 31), ('email', 'test@gmail.com')])

# --- Nested hash tables ---
nested_hash_table = {
    "person1": {"name": "Alice", "age": 30},
    "person2": {"name": "Bob", "age": 25}
}

print(nested_hash_table["person1"]["name"])  # Output: Alice
print(nested_hash_table["person2"]["age"])   # Output: 25

# --- Hash table with function values ---
def greet(name):
    return "Hello, " + name + "!"

function_hash_table = {
    "greet": greet
}

print(function_hash_table["greet"]("Alice"))  # Output: Hello, Alice!
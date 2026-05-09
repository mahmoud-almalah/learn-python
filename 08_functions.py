# Functions in Python

# --- Basic function ---

def greet():
    print("Hello, welcome to Python programming!")

greet()


# --- Function with parameter ---

def greet(name):
    print("Hello, " + name + "! Welcome to Python programming!")

greet("Alice")


# --- Function with return value ---

def add(a, b):
    return a + b

result = add(5, 3)
print("The sum of 5 and 3 is: " + str(result))


# --- Default parameter value ---

def greet(name="Guest"):
    print("Hello, " + name + "! Welcome to Python programming!")

greet()         # uses default → "Guest"
greet("Bob")    # uses provided argument


# --- *args (variable-length arguments) ---

def greet(*names):
    for name in names:
        print("Hello, " + name + "!")

greet("Alice", "Bob", "Charlie")


# --- Nested functions ---

def outer_function():
    print("This is the outer function.")

    def inner_function():
        print("This is the inner function.")

    inner_function()

outer_function()


# --- Passing a function as an argument ---

def greet(name):
    return "Hello, " + name + "!"

def print_greeting(func, name):
    print(func(name))

print_greeting(greet, "Alice")

# Conditions in Python

# --- if / elif / else ---

money = 1000

if money >= 1000:
    print("You have enough money to buy the item.")
else:
    print("You do not have enough money to buy the item.")


temperature = 30

if temperature > 30:
    print("It's a hot day.")
elif temperature > 20:
    print("It's a nice day.")
else:
    print("It's a cold day.")


# --- Logical Operators in conditions ---

age = 25
if age >= 18 and age < 65:
    print("You are an adult.")

day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")

is_raining = False
if not is_raining:
    print("It's not raining, you can go outside!")


# --- Ternary (one-line condition) ---

score = 50
message = "Congratulations! You passed." if score >= 60 else "Sorry, you failed."
print(message)

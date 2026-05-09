# Logical Operators: and / or / not

# and → both conditions must be True
age = 25
if age >= 18 and age < 65:
    print("You are an adult.")

# or → at least one condition must be True
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")

# not → negates the condition
is_raining = False
if not is_raining:
    print("It's not raining, you can go outside!")


# --- Practical Example: Payroll ---

hourly_rate = 20
hours_worked = 42
is_holiday = False
is_employee = True
has_overtime = hours_worked > 40

can_get_pay = is_employee and hours_worked > 0
can_get_bonus = has_overtime or is_holiday
should_skip_pay = not is_employee

print("Can get pay:", can_get_pay)
print("Can get bonus:", can_get_bonus)
print("Should skip pay:", should_skip_pay)

if can_get_pay and not should_skip_pay:
    regular_pay = min(hours_worked, 40) * hourly_rate
    overtime_pay = max(hours_worked - 40, 0) * hourly_rate * 1.5
    total_pay = regular_pay + overtime_pay
    print("Total pay:", total_pay)
else:
    print("No pay for this record.")

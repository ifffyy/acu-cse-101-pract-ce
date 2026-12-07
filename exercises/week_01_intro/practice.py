# ACU CSE 101: Week 01 Guided Workshop - The Way of the Program & Variables
# Think Python: Chapters 1 & 2
#
# Completed version: every part below is filled in following the
# "In-Class Goal" of each section.
# ==============================================================================

import math
from decimal import Decimal

# ------------------------------------------------------------------------------
# Part 1: Reading Text with input()
# input() pauses execution and waits for the user to type something.
# It ALWAYS returns the entered value as a string (str).
# ------------------------------------------------------------------------------
user_name = input("Enter your name: ")
print(f"Hello, {user_name}! Welcome to CSE 101.")


# ------------------------------------------------------------------------------
# Part 2: Integer Input & Type Conversion - int()
# ------------------------------------------------------------------------------
birth_year = int(input("Enter your birth year: "))
age = 2026 - birth_year
print(f"You will turn {age} years old in 2026.")


# ------------------------------------------------------------------------------
# Part 3: Float Input & Type Conversion - float()
# ------------------------------------------------------------------------------
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print("Fahrenheit:", fahrenheit)


# ------------------------------------------------------------------------------
# Part 4: Cleaning Input with .strip()
# ------------------------------------------------------------------------------
student_id = input("Enter your student ID: ").strip()
print(f"Registered student ID: '{student_id}'")


# ------------------------------------------------------------------------------
# Part 5: Float Comparison Pitfall & math.isclose()
# ------------------------------------------------------------------------------
float_sum = 0.1 + 0.2
print("0.1 + 0.2 =", float_sum)                            # 0.30000000000000004
print("float_sum == 0.3:", float_sum == 0.3)               # False
print("math.isclose(float_sum, 0.3):", math.isclose(float_sum, 0.3))  # True


# ------------------------------------------------------------------------------
# Part 6: Exact Financial Arithmetic with Decimal
# Note: build Decimals from strings, not floats, to avoid inheriting the error.
# ------------------------------------------------------------------------------
exact_sum = Decimal("0.1") + Decimal("0.2")
print("Exact Decimal sum:", exact_sum)                     # 0.3


# ------------------------------------------------------------------------------
# Part 7: Multiple Assignment & Variable Swapping
# ------------------------------------------------------------------------------
a, b = 12, 34
a, b = b, a
print(f"Swapped: a={a}, b={b}")                            # a=34, b=12


# ------------------------------------------------------------------------------
# Part 8: Chained Assignment & Re-binding
# ------------------------------------------------------------------------------
x = y = 50
x = x + 10
print(f"Rebound: x={x}, y={y}")                            # x=60, y=50


# ------------------------------------------------------------------------------
# Part 9: String Operations (+, *, len, and string methods)
# ------------------------------------------------------------------------------
first_name = "ada"
last_name = "lovelace"
full_name = (first_name + " " + last_name).title()
greeting_banner = "=" * 30

print(greeting_banner)
print(full_name)                                           # Ada Lovelace
print(full_name.upper())                                   # ADA LOVELACE
print(len(full_name))                                      # 12


# ------------------------------------------------------------------------------
# Part 10: String Formatting for print() (f-strings, precision & print parameters)
# ------------------------------------------------------------------------------
price = 49.9567
tax_rate = 0.08

print(f"${price:.2f}")                                     # $49.96
print(f"{tax_rate:.1%}")                                   # 8.0%
print("Python", "CSE101", "Acibadem", sep=" :: ")          # Python :: CSE101 :: Acibadem
print("Saving progress", end="... ")
print("Done!")                                             # Saving progress... Done!

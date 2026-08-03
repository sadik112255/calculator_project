"""
UI module handling menus, banners, and user input validation.
"""

def display_banner():
    print("=" * 40)
    print("           PYTHON CALCULATOR           ")
    print("=" * 40)


def display_menu():
    print("\nSelect Operation:")
    print("  1. Addition (+)")
    print("  2. Subtraction (-)")
    print("  3. Multiplication (*)")
    print("  4. Division (/)")
    print("  5. Exponentiation (^)")
    print("  6. Modulus (%)")
    print("  7. Square Root (√x)")
    print("  8. Percentage (%)")
    print("  9. Factorial (n!)")
    print("  0. Exit")


def get_number_input(prompt: str) -> float:
    while True:
        try:
            val = input(prompt).strip()
            return float(val)
        except ValueError:
            print("Invalid input! Please enter a valid number.")

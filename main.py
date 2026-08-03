#!/usr/bin/env python3
"""
Main entry point for the Calculator Application.
"""

from calculator.operations import add, subtract, multiply, divide, power, modulus
from calculator.ui import display_banner, display_menu, get_number_input


def main():
    display_banner()

    while True:
        display_menu()
        choice = input("\nEnter choice (0-6): ").strip()

        if choice == "0":
            print("\nGoodbye!")
            break

        if choice in ("1", "2", "3", "4", "5", "6"):
            num1 = get_number_input("Enter first number: ")
            num2 = get_number_input("Enter second number: ")

            try:
                if choice == "1":
                    res = add(num1, num2)
                    print(f"Result: {num1} + {num2} = {res}")
                elif choice == "2":
                    res = subtract(num1, num2)
                    print(f"Result: {num1} - {num2} = {res}")
                elif choice == "3":
                    res = multiply(num1, num2)
                    print(f"Result: {num1} * {num2} = {res}")
                elif choice == "4":
                    res = divide(num1, num2)
                    print(f"Result: {num1} / {num2} = {res}")
                elif choice == "5":
                    res = power(num1, num2)
                    print(f"Result: {num1} ^ {num2} = {res}")
                elif choice == "6":
                    res = modulus(num1, num2)
                    print(f"Result: {num1} % {num2} = {res}")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            print("Invalid selection! Please enter a choice between 0 and 6.")


if __name__ == "__main__":
    main()

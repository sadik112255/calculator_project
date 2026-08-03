#!/usr/bin/env python3
"""
Main entry point for the Calculator Application.
"""

from calculator.operations import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulus,
    square_root,
    calculate_percentage,
    factorial,
)
from calculator.ui import display_banner, display_menu, get_number_input


def main():
    display_banner()

    while True:
        display_menu()
        choice = input("\nEnter choice (0-9): ").strip()

        if choice == "0":
            print("\nGoodbye!")
            break

        if choice in ("1", "2", "3", "4", "5", "6", "8"):
            num1 = get_number_input("Enter first number (or total): ")
            num2 = get_number_input("Enter second number (or percent): ")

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
                elif choice == "8":
                    res = calculate_percentage(num1, num2)
                    print(f"Result: {num2}% of {num1} = {res}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice in ("7", "9"):
            num = get_number_input("Enter number: ")
            try:
                if choice == "7":
                    res = square_root(num)
                    print(f"Result: √{num} = {res}")
                elif choice == "9":
                    res = factorial(num)
                    print(f"Result: {int(num)}! = {res}")
            except ValueError as e:
                print(f"Error: {e}")

        else:
            print("Invalid selection! Please enter a choice between 0 and 9.")


if __name__ == "__main__":
    main()

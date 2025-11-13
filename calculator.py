import time
import sys
import os

# ------------------ Animation Functions ------------------

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end="")
        sys.stdout.flush()
        time.sleep(delay)
    print()

def loading(text="Loading", dots=3, delay=0.4):
    print(text, end="")
    for _ in range(dots):
        print(".", end="")
        sys.stdout.flush()
        time.sleep(delay)
    print("\n")

def banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    slow_print("======================================", 0.002)
    slow_print("🔥   PYTHON CLI ANIMATED CALCULATOR   🔥", 0.004)
    slow_print("======================================", 0.002)

# ------------------ Calculator Functions ------------------

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "❌ Error: Cannot divide by zero."

# ------------------ Program Start ------------------

loading("Initializing Calculator")
banner()
slow_print("Welcome to the Animated Calculator! 🚀")

while True:
    print("\nChoose an operation:")
    slow_print("1. ➕ Addition")
    slow_print("2. ➖ Subtraction")
    slow_print("3. ✖️ Multiplication")
    slow_print("4. ➗ Division")
    slow_print("5. 🚪 Exit")
    
    choice = input("\nEnter your choice (1-5): ")

    if choice == '5':
        loading("Exiting")
        slow_print("👋 Thank you for using the calculator!")
        break

    if choice not in ['1', '2', '3', '4']:
        slow_print("❌ Invalid choice, please try again.")
        continue

    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        slow_print("❌ Please enter valid numbers.")
        continue

    loading("Calculating")

    if choice == '1':
        result = add(num1, num2)
    elif choice == '2':
        result = subtract(num1, num2)
    elif choice == '3':
        result = multiply(num1, num2)
    elif choice == '4':
        result = divide(num1, num2)

    slow_print(f"✨ Result: {result}\n")

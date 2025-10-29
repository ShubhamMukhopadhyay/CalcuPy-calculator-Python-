# 🧮 Simple Python Calculator 🧠
# 💻 Performs Addition ➕, Subtraction ➖, Multiplication ✖️, and Division ➗
# 🚀 Includes recursive restart and dynamic operation handling using a dictionary.

import art

# ✨ Define basic math functions
def add(n1, n2):
    return n1 + n2  # ➕ Addition

def subtract(n1, n2):
    return n1 - n2  # ➖ Subtraction

def mul(n1, n2):
    return n1 * n2  # ✖️ Multiplication

def div(n1, n2):
    return n1 / n2  # ➗ Division


# ⚙️ Operations dictionary to map symbols to their functions
operations = {
    "+": add,
    "-": subtract,
    "*": mul,
    "/": div
}


# 🧠 Main calculator function
def calculator():
    print(art.logo)  # 🎨 Display calculator logo
    
    # 🧾 Take the first input number from user
    num1 = float(input("🔹 What is the first number?: "))
    should_continue = True

    while should_continue:
        # 📜 Display available operations
        print("\nAvailable Operations:")
        for symbol in operations:
            print(f"   {symbol}")

        # 🧩 Ask user to pick an operation
        operation_symbol = input("\nPick an operation: ")

        # ❌ Check for invalid operator
        if operation_symbol not in operations:
            print("⚠️ You entered an invalid operator! Please try again.")
        
        else:
            # 🧮 Take second input number
            num2 = float(input("🔹 What is the second number?: "))

            # ✅ Perform calculation using dictionary lookup
            answer = operations[operation_symbol](num1, num2)

            # 📊 Display result
            print(f"\n✨ {num1} {operation_symbol} {num2} = {answer}")

            # 🔁 Ask user if they want to continue
            choice = input(
                f"\nType 'y' to continue calculating with {answer}, "
                "or type 'n' to start a new calculation: "
            ).lower()

            # 🔄 Continue or restart
            if choice == "y":
                num1 = answer
            else:
                should_continue = False
                print("\n" * 20)
                calculator()  # 🔁 Restart the calculator fresh


# 🏁 Start the calculator program
calculator()

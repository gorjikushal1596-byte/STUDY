import os
def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
def calculator():
    num1 = float(input("Enter first number: "))
    for symbol in operations:
        print(symbol)
    continue_flag=True
    while continue_flag:    
        operation = input("Choose an operation: ")
        num2 = float(input("Enter second number: "))
        calculation_function = operations[operation]
        output = calculation_function(num1, num2)
        print(f"{num1} {operation} {num2} = {output}")
        should_continue = input("Type 'y' to continue or 'n' to start a new calculation and 'x' to exit: ").lower()
        if should_continue == 'y':
            num1 = output
        elif should_continue == 'n':
            continue_flag=False
            os.system('cls')
            calculator()
        elif should_continue == 'x':
            continue_flag=False
            print("Exiting the calculator. Goodbye!")    
calculator()            
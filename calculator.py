"""
Simple Calculator - Starter Code
Complete the TODOs to finish this project!
"""

def add(a: float, b: float) -> float:
    """Add two numbers."""
    # TODO: Implement addition
    return a+b

def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    # TODO: Implement subtraction
    return a-b

def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    # TODO: Implement multiplication
    return a*b

def divide(a: float, b: float) -> float:
    """Divide a by b. Handle division by zero!"""
    # TODO: Implement division
    # Remember to check if b is zero!
    if b == 0 :
        return "cannot divide by zero"
    else :
        return a/b

def main():
    print("=== Simple Calculator ===")
    
    # TODO: Get first number from user (use input() and convert to float)
    a = int(input("Enter num1:"))
    
    # TODO: Get second number from user
    b = int(input("Enter num2:"))
    
    # TODO: Ask user for operation (+, -, *, /)
    operation = input("Enter your choice(+, -, *, /):")

    

    
    # TODO: Use if/elif/else (or match) to call the right function
    # and store the result
    result = None
    match operation:
        case "+" :
            result = add(a, b)
        case "-" :
            result = subtract(a, b)
        case "*" :
            result = multiply(a, b)
        case "/" :
            result = divide(a, b)
        case _:
            print("Invalid operation.")    

    
    # TODO: Print the result in a nice format
    # Example: "10 + 5 = 15"
    print(f"{a} {operation} {b} = {result}")

if __name__ == "__main__":
    main()
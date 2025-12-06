def add(a, b):
    """Add two numbers and return the result.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        The sum of a and b
    """
    return a + b


def subtract(a, b):
    """Subtract the second number from the first number and return the result.
    
    Args:
        a: First number (minuend)
        b: Second number (subtrahend)
    
    Returns:
        The difference of a minus b
    """
    return a - b


def multiply(a, b):
    """Multiply two numbers and return the result.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        The product of a and b
    """
    return a * b


def divide(a, b):
    """Divide the first number by the second number and return the result.
    
    Args:
        a: First number (dividend)
        b: Second number (divisor)
    
    Returns:
        The quotient of a divided by b
    
    Raises:
        ZeroDivisionError: If b is zero
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def evaluate_expression(expression: str) -> float:
    """Evaluate a simple expression like '5 + 3'.
    
    Args:
        expression: A string containing a mathematical expression
        
    Returns:
        The result of the calculation
    """
    # Remove spaces
    expression = expression.replace(" ", "")
    
    # Check for simple operator (+, -, *, /)
    operators = ['+', '-', '*', '/']
    for op in operators:
        if op in expression:
            parts = expression.split(op)
            if len(parts) == 2:
                try:
                    a = float(parts[0])
                    b = float(parts[1])
                    
                    if op == '+':
                        return add(a, b)
                    elif op == '-':
                        return subtract(a, b)
                    elif op == '*':
                        return multiply(a, b)
                    elif op == '/':
                        return divide(a, b)
                except ValueError:
                    raise ValueError(f"Invalid expression: {expression}")
                except ZeroDivisionError:
                    raise ZeroDivisionError("Cannot divide by zero")
    
    # If no operator found or invalid expression
    raise ValueError(f"Invalid expression: {expression}")


def interactive_calculator():
    """Start an interactive calculator session."""
    print("Welcome to the Simple Calculator!")
    print("Enter expressions like '5 + 3' or 'quit' to exit")
    
    while True:
        try:
            user_input = input(">>> ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            else:
                # Assume it's a calculation expression
                try:
                    result = evaluate_expression(user_input)
                    print(result)
                except (ValueError, ZeroDivisionError) as e:
                    print(f"Error: {e}")
                    
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


# Run the interactive calculator when the module is executed directly
if __name__ == "__main__":
    interactive_calculator()




    
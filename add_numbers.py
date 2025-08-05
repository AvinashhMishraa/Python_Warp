"""
A simple module for mathematical operations.
"""

def add_two_numbers(a, b):
    """
    Add two numbers together and return the result.
    
    Args:
        a (int or float): The first number
        b (int or float): The second number
    
    Returns:
        int or float: The sum of a and b
    """
    return a + b

# Example usage
if __name__ == "__main__":
    # Test the function
    num1 = 10
    num2 = 5
    result = add_two_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")
    
    # Test with different numbers
    result2 = add_two_numbers(3.5, 2.7)
    print(f"The sum of 3.5 and 2.7 is: {result2}")

"""
A simple module for mathematical operations.
"""

def add_two_numbers(a, b):
    return a + b


if __name__ == "__main__":
    num1 = 10
    num2 = 5
    result = add_two_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")
    
    result2 = add_two_numbers(3.5, 2.7)
    print(f"The sum of 3.5 and 2.7 is: {result2}")

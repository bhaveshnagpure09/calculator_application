"""
Smart Calculator Logic Module

This module provides the core calculator business logic for performing arithmetic operations.
The Calculator class is stateless and independent of any UI implementation.

Classes:
    Calculator: Pure calculation engine for arithmetic operations
"""


class Calculator:
    """
    Calculator class for performing arithmetic operations.
    
    This class provides stateless methods for basic arithmetic operations.
    All methods accept numeric input and return float results rounded to 6 decimal places.
    """
    
    def add(self, a, b):
        """
        Add two numbers.
        
        Args:
            a: First operand (int, float, or numeric string)
            b: Second operand (int, float, or numeric string)
            
        Returns:
            float: Sum of a and b, rounded to 6 decimal places
            
        Raises:
            ValueError: If inputs cannot be converted to float
        """
        try:
            a = float(a)
            b = float(b)
            return round(a + b, 6)
        except (TypeError, ValueError) as e:
            raise ValueError(f"could not convert string to float: invalid input") from e
    
    def subtract(self, a, b):
        """
        Subtract two numbers.
        
        Args:
            a: First operand (minuend)
            b: Second operand (subtrahend)
            
        Returns:
            float: Difference (a - b), rounded to 6 decimal places
            
        Raises:
            ValueError: If inputs cannot be converted to float
        """
        try:
            a = float(a)
            b = float(b)
            return round(a - b, 6)
        except (TypeError, ValueError) as e:
            raise ValueError(f"could not convert string to float: invalid input") from e
    
    def multiply(self, a, b):
        """
        Multiply two numbers.
        
        Args:
            a: First operand (factor)
            b: Second operand (factor)
            
        Returns:
            float: Product (a * b), rounded to 6 decimal places
            
        Raises:
            ValueError: If inputs cannot be converted to float
        """
        try:
            a = float(a)
            b = float(b)
            return round(a * b, 6)
        except (TypeError, ValueError) as e:
            raise ValueError(f"could not convert string to float: invalid input") from e
    
    def divide(self, a, b):
        """
        Divide two numbers.
        
        Args:
            a: First operand (dividend)
            b: Second operand (divisor)
            
        Returns:
            float: Quotient (a / b), rounded to 6 decimal places
            
        Raises:
            ValueError: If b is zero or inputs cannot be converted to float
        """
        try:
            a = float(a)
            b = float(b)
        except (TypeError, ValueError) as e:
            raise ValueError(f"could not convert string to float: invalid input") from e
        
        if b == 0:
            raise ValueError("Cannot divide by zero")
        
        return round(a / b, 6)

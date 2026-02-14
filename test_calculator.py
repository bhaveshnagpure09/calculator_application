"""
Smart Calculator Unit Tests

This module contains comprehensive unit tests for the Calculator class.
Tests are written using pytest framework.

Test Coverage:
    - test_addition: Basic addition operations
    - test_subtraction: Basic subtraction operations
    - test_multiplication: Basic multiplication operations
    - test_division: Basic division operations
    - test_division_by_zero: Division by zero error handling
    - test_negative_numbers: Operations with negative operands
    - test_float_precision: Floating-point precision and rounding
    - test_invalid_input: Invalid input error handling
    - test_large_numbers: Large number handling
"""

import pytest
from calculator_logic import Calculator


class TestCalculator:
    """Test suite for Calculator class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.calc = Calculator()
    
    def test_addition(self):
        """Test addition operation with various inputs."""
        assert self.calc.add(5, 3) == 8.0
        assert self.calc.add(-5, 3) == -2.0
        assert self.calc.add(0, 0) == 0.0
        assert self.calc.add(0.1, 0.2) == pytest.approx(0.3, rel=1e-5)
        assert self.calc.add(5.5, 3.2) == 8.7
    
    def test_subtraction(self):
        """Test subtraction operation with various inputs."""
        assert self.calc.subtract(10, 3) == 7.0
        assert self.calc.subtract(3, 10) == -7.0
        assert self.calc.subtract(0, 0) == 0.0
        assert self.calc.subtract(5.5, 3.2) == pytest.approx(2.3, rel=1e-5)
        assert self.calc.subtract(-5, -3) == -2.0
    
    def test_multiplication(self):
        """Test multiplication operation with various inputs."""
        assert self.calc.multiply(4, 5) == 20.0
        assert self.calc.multiply(-4, 5) == -20.0
        assert self.calc.multiply(0, 999) == 0.0
        assert self.calc.multiply(3.5, 2) == 7.0
        assert self.calc.multiply(2.2, 3.3) == pytest.approx(7.26, rel=1e-5)
    
    def test_division(self):
        """Test division operation with valid inputs."""
        assert self.calc.divide(10, 2) == 5.0
        assert self.calc.divide(1, 3) == pytest.approx(0.333333, rel=1e-5)
        assert self.calc.divide(0, 5) == 0.0
        assert self.calc.divide(-10, 2) == -5.0
        assert self.calc.divide(2.2, 4.4) == 0.5
    
    def test_division_by_zero(self):
        """Test that division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(10, 0)
        
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(0, 0)
    
    def test_negative_numbers(self):
        """Test operations with negative operands."""
        assert self.calc.add(-5, -3) == -8.0
        assert self.calc.subtract(-5, -3) == -2.0
        assert self.calc.multiply(-4, -5) == 20.0
        assert self.calc.divide(-10, -2) == 5.0
        assert self.calc.add(5, -3) == 2.0
    
    def test_float_precision(self):
        """Test floating-point precision and 6-decimal-place rounding."""
        result = self.calc.divide(2, 3)
        assert result == pytest.approx(0.666667, rel=1e-5)
        assert len(str(result).split('.')[-1]) <= 6 or result == int(result)
        
        # Test rounding behavior
        assert self.calc.divide(1, 3) == pytest.approx(0.333333, rel=1e-5)
        assert self.calc.multiply(0.1, 0.1) == pytest.approx(0.01, rel=1e-5)
    
    def test_invalid_input(self):
        """Test that invalid input raises ValueError."""
        with pytest.raises(ValueError):
            self.calc.add("abc", 5)
        
        with pytest.raises(ValueError):
            self.calc.subtract(10, "xyz")
        
        with pytest.raises(ValueError):
            self.calc.multiply("invalid", "input")
        
        with pytest.raises(ValueError):
            self.calc.divide(10, "")
    
    def test_large_numbers(self):
        """Test operations with very large numbers."""
        result = self.calc.add(1e15, 1)
        assert result > 0
        assert isinstance(result, float)
        
        result = self.calc.multiply(1e10, 1e10)
        assert result > 0
        
        result = self.calc.divide(1e20, 1e10)
        assert result == 1e10

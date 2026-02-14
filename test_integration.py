"""
Integration tests for the Calculator Application.

Tests the full flow from UI to Calculator logic without launching the GUI window.
Verifies all components work together correctly.
"""

import pytest
from calculator_logic import Calculator
from ui import CalculatorApp


@pytest.fixture
def calculator_app():
    """Fixture to create and clean up a CalculatorApp instance."""
    app = CalculatorApp()
    app.withdraw()  # Hide the window
    yield app
    try:
        app.destroy()
    except:
        pass  # App may already be destroyed


class TestCalculatorIntegration:
    """Integration tests for Calculator + UI components."""

    def test_calculator_instance(self):
        """Test that Calculator can be instantiated."""
        calc = Calculator()
        assert calc is not None

    def test_calculator_operations(self):
        """Test core calculator operations work."""
        calc = Calculator()
        assert calc.add(5, 3) == 8.0
        assert calc.subtract(10, 4) == 6.0
        assert calc.multiply(4, 2.5) == 10.0
        assert calc.divide(10, 2) == 5.0

    def test_calculator_division_by_zero(self):
        """Test division by zero raises error."""
        calc = Calculator()
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(5, 0)

    def test_calculator_precision(self):
        """Test 6-decimal precision."""
        calc = Calculator()
        # 0.1 + 0.2 should equal 0.3 after rounding
        result = calc.add(0.1, 0.2)
        assert result == 0.3
        # Division precision test
        result = calc.divide(1, 3)
        assert result == round(1/3, 6)

    def test_calculator_app_creation(self, calculator_app):
        """Test that CalculatorApp can be instantiated without launching GUI."""
        app = calculator_app
        
        # Verify the app has a Calculator instance
        assert app.calculator is not None
        assert isinstance(app.calculator, Calculator)
        
        # Verify state is initialized
        assert app.display_text == ""
        assert app.previous_operand is None
        assert app.pending_operator is None
        assert app.should_clear_next == False

    def test_calculator_app_display_state(self, calculator_app):
        """Test display state management."""
        app = calculator_app
        
        # Verify initial state
        assert app.display_text == ""
        
        # Simulate number click
        app.on_number_clicked("5")
        assert app.display_text == "5"
        assert app.display.get() == "5"
        
        # Simulate another digit
        app.on_number_clicked("3")
        assert app.display_text == "53"
        assert app.display.get() == "53"

    def test_calculator_app_operators(self, calculator_app):
        """Test operator functionality."""
        app = calculator_app
        
        # Enter first operand
        app.on_number_clicked("5")
        assert app.display_text == "5"
        
        # Click operator - display should show "5 +"
        app.on_operator_clicked("+")
        assert app.previous_operand == 5.0
        assert app.pending_operator == "+"
        assert app.display_text == ""
        assert app.display.get() == "5.0 +"
        
        # Enter second operand
        app.on_number_clicked("3")
        assert app.display_text == "3"
        assert "5.0 + 3" in app.display.get()  # Display shows "5.0 + 3"
        
        # Click equals - display should show full expression with result
        app.on_equals_clicked()
        assert "5.0 + 3" in app.display.get() and "= 8" in app.display.get()

    def test_calculator_app_clear(self, calculator_app):
        """Test clear functionality."""
        app = calculator_app
        
        # Enter some values
        app.on_number_clicked("5")
        app.on_number_clicked("3")
        assert app.display_text == "53"
        
        # Clear
        app.on_clear_clicked()
        assert app.display_text == ""
        assert app.previous_operand is None
        assert app.pending_operator is None
        assert app.display.get() == ""

    def test_calculator_app_division_by_zero(self, calculator_app):
        """Test division by zero error handling in UI."""
        app = calculator_app
        
        # Enter: 5 / 0 =
        app.on_number_clicked("5")
        app.on_operator_clicked("/")
        app.on_number_clicked("0")
        app.on_equals_clicked()
        
        # Should display error message
        display_value = app.display.get()
        assert "Error" in display_value or "Cannot divide by zero" in display_value

    def test_calculator_app_decimal(self, calculator_app):
        """Test decimal point functionality."""
        app = calculator_app
        
        # Enter 3.14
        app.on_number_clicked("3")
        app.on_decimal_clicked()
        app.on_number_clicked("1")
        app.on_number_clicked("4")
        assert app.display_text == "3.14"
        
        # Prevent double decimals
        app.on_decimal_clicked()
        assert app.display_text == "3.14"  # Should not change

    def test_calculator_app_operator_chaining(self, calculator_app):
        """Test operator chaining (5 + 3 * 2)."""
        app = calculator_app
        
        # Enter 5
        app.on_number_clicked("5")
        # Operator +
        app.on_operator_clicked("+")
        # Enter 3
        app.on_number_clicked("3")
        # Operator * (should calculate 5+3=8 first, then set *)
        app.on_operator_clicked("*")
        # The intermediate result should be 8
        assert app.previous_operand == 8.0
        assert app.pending_operator == "*"
        
        # Enter 2
        app.on_number_clicked("2")
        # Equals (should calculate 8*2=16)
        app.on_equals_clicked()
        assert app.display_text == "16.0"
        # Check for the expression with floats
        display_val = app.display.get()
        assert "8" in display_val and "*" in display_val and "2" in display_val and "16" in display_val

    def test_full_calculation_flow(self, calculator_app):
        """Test a complete calculation flow."""
        app = calculator_app
        
        # Calculate: 10.5 + 4.2 - 2.7 * 2 =
        # Should be: (10.5 + 4.2) - (result - 2.7) * 2
        # Actually: ((10.5 + 4.2) - 2.7) * 2 = 11.2 * 2 = 22.4
        
        for digit in "10":
            app.on_number_clicked(digit)
        app.on_decimal_clicked()
        app.on_number_clicked("5")
        
        app.on_operator_clicked("+")
        
        app.on_number_clicked("4")
        app.on_decimal_clicked()
        app.on_number_clicked("2")
        
        app.on_operator_clicked("-")
        
        app.on_number_clicked("2")
        app.on_decimal_clicked()
        app.on_number_clicked("7")
        
        app.on_operator_clicked("*")
        
        app.on_number_clicked("2")
        
        app.on_equals_clicked()
        
        # Verify result is a valid number (extract result after "=")
        result_str = app.display.get()
        if "=" in result_str:
            # Expression format: "... = result"
            result_part = result_str.split("=")[1].strip()
            try:
                result = float(result_part)
                assert result > 0  # Should be positive
                assert isinstance(result, float)
            except ValueError:
                pytest.fail(f"Display should show a valid number after '=', got: {result_part}")
        else:
            # Just a number result
            try:
                result = float(result_str)
                assert result > 0
            except ValueError:
                pytest.fail(f"Display should show a number, got: {result_str}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

"""
Smart Calculator UI Module

This module provides the CustomTkinter-based graphical user interface for the calculator.
The CalculatorApp class manages the UI state and event handling, delegating calculations to the Calculator class.

Classes:
    CalculatorApp: Main UI application using CustomTkinter
"""

try:
    import customtkinter as ctk
except ImportError:
    raise ImportError("CustomTkinter is required. Install with: pip install customtkinter")

from calculator_logic import Calculator


class CalculatorApp(ctk.CTk):
    """
    Calculator application with CustomTkinter UI.
    
    This class manages the calculator interface and handles user interactions.
    """
    
    def __init__(self):
        """Initialize the calculator application."""
        super().__init__()
        
        # Window configuration
        self.title("Calculator")
        self.geometry("400x500")
        self.minsize(300, 400)
        self.configure(fg_color="#f0f0f0")
        
        # Initialize calculator logic
        self.calculator = Calculator()
        
        # State management
        self.display_text = ""
        self.expression_text = ""  # For showing full expression
        self.previous_operand = None
        self.pending_operator = None
        self.should_clear_next = False
        self.last_operator = None
        self.last_operand = None
        
        # Configure grid layout
        self.grid_rowconfigure(0, weight=0)  # Display
        for i in range(1, 6):
            self.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)
        
        # Create UI components
        self._create_display()
        self._create_buttons()
    
    def _create_display(self):
        """Create the display widget."""
        self.display = ctk.CTkEntry(
            self,
            font=("Helvetica", 28, "bold"),
            fg_color="white",
            text_color="black",
            border_width=0,
            state="readonly"
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        self._update_display("")
    
    def _update_display(self, text):
        """Update display with new text."""
        self.display.configure(state="normal")
        self.display.delete(0, "end")
        self.display.insert(0, text)
        self.display.configure(state="readonly")
    
    def _create_buttons(self):
        """Create button grid."""
        # Button layout: rows 1-5, columns 0-3
        # Row 1-3: 7-9, 4-6, 1-3 (3 cols) + operators (1 col each)
        # Row 4: 0 (2 cols), decimal and operations
        # Row 5: Clear, Equals
        
        # Row 1: 7, 8, 9, /
        self._create_number_button("7", row=1, col=0)
        self._create_number_button("8", row=1, col=1)
        self._create_number_button("9", row=1, col=2)
        self._create_operator_button("/", row=1, col=3)
        
        # Row 2: 4, 5, 6, *
        self._create_number_button("4", row=2, col=0)
        self._create_number_button("5", row=2, col=1)
        self._create_number_button("6", row=2, col=2)
        self._create_operator_button("*", row=2, col=3)
        
        # Row 3: 1, 2, 3, -
        self._create_number_button("1", row=3, col=0)
        self._create_number_button("2", row=3, col=1)
        self._create_number_button("3", row=3, col=2)
        self._create_operator_button("-", row=3, col=3)
        
        # Row 4: 0 (span 2), decimal, +
        self._create_number_button("0", row=4, col=0, colspan=2)
        self._create_decimal_button(".", row=4, col=2)
        self._create_operator_button("+", row=4, col=3)
        
        # Row 5: Clear (span 2), Equals (span 2)
        self._create_clear_button("C", row=5, col=0, colspan=2)
        self._create_equals_button("=", row=5, col=2, colspan=2)
    
    def _create_number_button(self, digit, row, col, colspan=1):
        """Create a numeric button."""
        btn = ctk.CTkButton(
            self,
            text=digit,
            font=("Helvetica", 16, "bold"),
            fg_color="#ffffff",
            text_color="#000000",
            hover_color="#e8e8e8",
            corner_radius=10,
            command=lambda: self.on_number_clicked(digit)
        )
        btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")
    
    def _create_operator_button(self, operator, row, col):
        """Create an operator button."""
        btn = ctk.CTkButton(
            self,
            text=operator,
            font=("Helvetica", 16, "bold"),
            fg_color="#1976d2",
            text_color="white",
            hover_color="#1565c0",
            corner_radius=10,
            command=lambda: self.on_operator_clicked(operator)
        )
        btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
    
    def _create_decimal_button(self, decimal, row, col):
        """Create a decimal point button."""
        btn = ctk.CTkButton(
            self,
            text=decimal,
            font=("Helvetica", 16, "bold"),
            fg_color="#ffffff",
            text_color="#000000",
            hover_color="#e8e8e8",
            corner_radius=10,
            command=lambda: self.on_decimal_clicked()
        )
        btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
    
    def _create_clear_button(self, label, row, col, colspan=1):
        """Create a clear button."""
        btn = ctk.CTkButton(
            self,
            text=label,
            font=("Helvetica", 16, "bold"),
            fg_color="#000000",
            text_color="white",
            hover_color="#333333",
            corner_radius=10,
            command=self.on_clear_clicked
        )
        btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")
    
    def _create_equals_button(self, label, row, col, colspan=1):
        """Create an equals button."""
        btn = ctk.CTkButton(
            self,
            text=label,
            font=("Helvetica", 16, "bold"),
            fg_color="#1976d2",
            text_color="white",
            hover_color="#1565c0",
            corner_radius=10,
            command=self.on_equals_clicked
        )
        btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")
    
    def on_number_clicked(self, digit):
        """Handle numeric button click."""
        if self.should_clear_next:
            self.display_text = digit
            self.should_clear_next = False
        else:
            # Limit display length
            if len(self.display_text) < 20:
                self.display_text += digit
        
        # Show expression if operator is pending, otherwise just the number
        if self.pending_operator is not None:
            display_expr = f"{self.previous_operand} {self.pending_operator} {self.display_text}"
            self._update_display(display_expr)
        else:
            self._update_display(self.display_text)
    
    def on_operator_clicked(self, operator):
        """Handle operator button click."""
        # If display is empty, ignore
        if not self.display_text:
            return
        
        # If pending operator already set, execute it first
        if self.pending_operator is not None and self.previous_operand is not None:
            try:
                current = float(self.display_text)
                result = self._perform_calculation(
                    self.previous_operand, 
                    self.pending_operator, 
                    current
                )
                self.display_text = str(result)
                self.previous_operand = result
            except ValueError as e:
                self._update_display(f"Error: {e}")
                self.pending_operator = None
                return
        else:
            self.previous_operand = float(self.display_text)
        
        # Set new operator and show expression
        self.pending_operator = operator
        self.should_clear_next = True
        # Display: "operand operator"
        self.expression_text = f"{self.previous_operand} {operator}"
        self._update_display(self.expression_text)
        self.display_text = ""  # Clear input for next operand
    
    def on_decimal_clicked(self):
        """Handle decimal point button click."""
        # If should clear, start fresh with "0."
        if self.should_clear_next:
            self.display_text = "0."
            self.should_clear_next = False
        else:
            # Only add decimal if not already present
            if "." not in self.display_text and len(self.display_text) < 20:
                if not self.display_text:
                    self.display_text = "0."
                else:
                    self.display_text += "."
        
        self._update_display(self.display_text)
    
    def on_equals_clicked(self):
        """Handle equals button click."""
        # If no pending operator, check for repeat equals
        if self.pending_operator is None:
            if self.last_operator is not None and self.last_operand is not None:
                # Repeat last operation
                try:
                    current = float(self.display_text)
                    result = self._perform_calculation(
                        current,
                        self.last_operator,
                        self.last_operand
                    )
                    self.display_text = str(result)
                    self.previous_operand = result
                    # Show full expression with result
                    self.expression_text = f"{current} {self.last_operator} {self.last_operand} = {result}"
                    self._update_display(self.expression_text)
                    self.should_clear_next = True
                except ValueError as e:
                    self._update_display(f"Error: {e}")
            return
        
        # If display is empty with pending operator, show invalid
        if not self.display_text:
            self._update_display("Invalid input")
            self.pending_operator = None
            return
        
        try:
            current = float(self.display_text)
            result = self._perform_calculation(
                self.previous_operand,
                self.pending_operator,
                current
            )
            
            # Store for repeat equals
            self.last_operator = self.pending_operator
            self.last_operand = current
            
            # Display full expression with result
            self.expression_text = f"{self.previous_operand} {self.pending_operator} {current} = {result}"
            self.display_text = str(result)
            self.previous_operand = result
            self.pending_operator = None
            self.should_clear_next = True
            
            self._update_display(self.expression_text)
        except ValueError as e:
            self._update_display(f"Error: {e}")
            self.pending_operator = None
    
    def on_clear_clicked(self):
        """Handle clear button click."""
        self.display_text = ""
        self.expression_text = ""
        self.previous_operand = None
        self.pending_operator = None
        self.should_clear_next = False
        self.last_operator = None
        self.last_operand = None
        self._update_display("")
    
    def _perform_calculation(self, operand1, operator, operand2):
        """Perform calculation using Calculator class."""
        if operator == "+":
            return self.calculator.add(operand1, operand2)
        elif operator == "-":
            return self.calculator.subtract(operand1, operand2)
        elif operator == "*":
            return self.calculator.multiply(operand1, operand2)
        elif operator == "/":
            return self.calculator.divide(operand1, operand2)
        else:
            raise ValueError(f"Unknown operator: {operator}")
    
    def run(self):
        """Start the application's event loop."""
        self.mainloop()

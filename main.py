"""
Smart Calculator Application Entry Point

This module serves as the main entry point for the calculator application.
It initializes and starts the UI.
"""

from ui import CalculatorApp


def main():
    """Start the calculator application."""
    app = CalculatorApp()
    app.run()


if __name__ == "__main__":
    main()

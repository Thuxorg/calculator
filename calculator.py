"""
Modern Calculator Application
Author: athumanimlenga
Description: A feature-rich calculator with modern UI and keyboard support
"""

import tkinter as tk
from tkinter import font
import math


class Calculator:
    """Main Calculator Class"""
    
    def __init__(self, root):
        """
        Initialize the calculator
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Modern Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg='#2b2b2b')
        
        # Initialize calculator state
        self.current_input = "0"
        self.previous_result = ""
        self.operation = ""
        self.memory = 0
        self.waiting_for_operand = False
        
        # Create UI components
        self.setup_ui()
        
        # Setup keyboard bindings
        self.setup_keyboard_bindings()
        
        # Initialize fonts
        self.setup_fonts()
    
    def setup_ui(self):
        """Setup all UI components"""
        self.create_display()
        self.create_buttons()
    
    def setup_fonts(self):
        """Initialize custom fonts"""
        self.display_font = font.Font(family='Arial', size=40, weight='bold')
        self.result_font = font.Font(family='Arial', size=20)
        self.button_font = font.Font(family='Arial', size=24, weight='bold')
    
    def create_display(self):
        """
        Create the calculator display area
        
        Creates two display lines:
        - Upper line: Shows previous operation and result
        - Lower line: Shows current input
        """
        # Main display frame
        display_frame = tk.Frame(
            self.root, 
            height=150, 
            bg='#2b2b2b',
            padx=20,
            pady=10
        )
        display_frame.pack(expand=True, fill='both')
        display_frame.pack_propagate(False)
        
        # Previous result/operation display (upper line)
        self.previous_label = tk.Label(
            display_frame,
            text="",
            anchor='e',
            bg='#2b2b2b',
            fg='#888888',
            font=self.result_font,
            height=1
        )
        self.previous_label.pack(fill='x', side='top', pady=(10, 5))
        
        # Current input display (lower line)
        self.display_label = tk.Label(
            display_frame,
            text=self.current_input,
            anchor='e',
            bg='#2b2b2b',
            fg='white',
            font=self.display_font,
            height=2
        )
        self.display_label.pack(fill='x', side='bottom', pady=(5, 10))
    
    def create_buttons(self):
        """
        Create calculator buttons in a grid layout
        
        Button types:
        - Number buttons (0-9, .)
        - Operator buttons (+, -, ×, /, =)
        - Special buttons (C, ⌫, %, ±)
        - Memory buttons (MC, MR, M+, M-)
        """
        # Button layout configuration
        button_layout = [
            ['MC', 'MR', 'M+', 'M−', 'C', '⌫', '%', '/'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '−'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]
        
        # Button frame
        button_frame = tk.Frame(self.root, bg='#2b2b2b', padx=10, pady=10)
        button_frame.pack(expand=True, fill='both')
        
        # Configure grid weights
        for i in range(6):  # 5 rows + 1 memory row
            button_frame.rowconfigure(i, weight=1)
        for j in range(4):
            button_frame.columnconfigure(j, weight=1)
        
        # Button color scheme
        self.button_colors = {
            'number': {'bg': '#333333', 'fg': 'white', 'hover': '#444444'},
            'operator': {'bg': '#ff9500', 'fg': 'white', 'hover': '#ffaa33'},
            'special': {'bg': '#a6a6a6', 'fg': 'black', 'hover': '#bfbfbf'},
            'equals': {'bg': '#ff9500', 'fg': 'white', 'hover': '#ffaa33'},
            'memory': {'bg': '#555555', 'fg': 'white', 'hover': '#666666'}
        }
        
        # Create buttons
        for row_idx, row in enumerate(button_layout):
            for col_idx, text in enumerate(row):
                # Determine button type
                btn_type = self.get_button_type(text)
                
                # Create button
                btn = self.create_button(
                    button_frame, 
                    text, 
                    btn_type,
                    row_idx, 
                    col_idx
                )
                
                # Store reference if needed
                if hasattr(self, 'buttons'):
                    self.buttons[text] = btn
    
    def get_button_type(self, text):
        """
        Determine button type based on text
        
        Args:
            text: Button text
            
        Returns:
            str: Button type
        """
        if text in ['MC', 'MR', 'M+', 'M−']:
            return 'memory'
        elif text in ['C', '⌫', '%', '±']:
            return 'special'
        elif text == '=':
            return 'equals'
        elif text in ['+', '−', '×', '/', '=']:
            return 'operator'
        else:
            return 'number'
    
    def create_button(self, parent, text, btn_type, row, col):
        """
        Create a single button with styling
        
        Args:
            parent: Parent widget
            text: Button text
            btn_type: Button type
            row: Grid row
            col: Grid column
            
        Returns:
            tk.Button: Created button
        """
        colors = self.button_colors[btn_type]
        
        btn = tk.Button(
            parent,
            text=text,
            font=self.button_font,
            borderwidth=0,
            relief='flat',
            bg=colors['bg'],
            fg=colors['fg'],
            activebackground=colors['hover'],
            activeforeground=colors['fg'],
            cursor='hand2'
        )
        
        # Add hover effects
        btn.bind('<Enter>', lambda e, b=btn, t=btn_type: self.on_button_enter(e, b, t))
        btn.bind('<Leave>', lambda e, b=btn, t=btn_type: self.on_button_leave(e, b, t))
        
        # Bind click event
        btn.config(command=lambda t=text: self.on_button_click(t))
        
        # Position in grid (with column span for memory buttons)
        colspan = 1
        if row == 0 and col >= 4:  # Memory row has 4 memory buttons + 4 special buttons
            colspan = 1
            if text == 'C':
                col = 4
            elif text == '⌫':
                col = 5
            elif text == '%':
                col = 6
            elif text == '/':
                col = 7
        
        btn.grid(
            row=row, 
            column=col, 
            columnspan=colspan,
            padx=5, 
            pady=5, 
            sticky='nsew'
        )
        
        return btn
    
    def on_button_enter(self, event, button, btn_type):
        """Handle button hover enter"""
        button.config(bg=self.button_colors[btn_type]['hover'])
    
    def on_button_leave(self, event, button, btn_type):
        """Handle button hover leave"""
        button.config(bg=self.button_colors[btn_type]['bg'])
    
    def on_button_click(self, value):
        """
        Handle button click events
        
        Args:
            value: Button value/command
        """
        # Memory operations
        if value in ['MC', 'MR', 'M+', 'M−']:
            self.handle_memory_operation(value)
        
        # Clear operations
        elif value == 'C':
            self.clear_all()
        
        # Delete operations
        elif value == '⌫':
            self.backspace()
        
        # Sign operations
        elif value == '±':
            self.toggle_sign()
        
        # Percentage operations
        elif value == '%':
            self.percentage()
        
        # Calculation operations
        elif value == '=':
            self.calculate()
        
        # Arithmetic operations
        elif value in ['+', '−', '×', '/']:
            self.set_operation(value)
        
        # Number/digit input
        else:
            self.input_digit(value)
    
    def handle_memory_operation(self, operation):
        """
        Handle memory operations
        
        Args:
            operation: Memory operation (MC, MR, M+, M-)
        """
        try:
            current_value = float(self.current_input)
            
            if operation == 'MC':  # Memory Clear
                self.memory = 0
            
            elif operation == 'MR':  # Memory Recall
                self.current_input = str(self.memory)
                self.update_display()
            
            elif operation == 'M+':  # Memory Add
                self.memory += current_value
            
            elif operation == 'M−':  # Memory Subtract
                self.memory -= current_value
            
            # Update display to show memory was used
            if operation in ['MR']:
                self.waiting_for_operand = True
        
        except ValueError:
            self.current_input = "Error"
            self.update_display()
    
    def input_digit(self, digit):
        """
        Handle digit input (0-9, .)
        
        Args:
            digit: Digit to input
        """
        # Handle decimal point
        if digit == '.':
            if '.' in self.current_input:
                return  # Prevent multiple decimal points
            if self.current_input == "0" or self.waiting_for_operand:
                self.current_input = "0."
            else:
                self.current_input += '.'
        
        # Handle digits
        else:
            if self.current_input == "0" or self.waiting_for_operand:
                self.current_input = digit
                self.waiting_for_operand = False
            else:
                self.current_input += digit
        
        self.update_display()
    
    def set_operation(self, op):
        """
        Set arithmetic operation
        
        Args:
            op: Operation symbol (+, −, ×, /)
        """
        if self.current_input and not self.waiting_for_operand:
            # If we already have an operation pending, calculate it first
            if self.operation and self.previous_result:
                self.calculate()
            
            # Store current operation
            self.operation = op
            self.previous_result = self.current_input
            self.waiting_for_operand = True
            
            # Update display with operation
            self.update_display(show_operation=True)
    
    def calculate(self):
        """Perform calculation based on current state"""
        if not self.previous_result or not self.operation or self.waiting_for_operand:
            return
        
        try:
            # Convert to calculation symbols
            calc_op = self.operation.replace('×', '*').replace('−', '-')
            
            # Build expression
            expression = f"{self.previous_result}{calc_op}{self.current_input}"
            
            # Evaluate safely
            result = self.safe_eval(expression)
            
            # Format result
            formatted_result = self.format_result(result)
            
            # Update state
            self.current_input = formatted_result
            self.previous_result = ""
            self.operation = ""
            self.waiting_for_operand = True
        
        except (ZeroDivisionError, ValueError, SyntaxError):
            self.current_input = "Error"
            self.previous_result = ""
            self.operation = ""
        
        self.update_display()
    
    def safe_eval(self, expression):
        """
        Safely evaluate mathematical expression
        
        Args:
            expression: Mathematical expression string
            
        Returns:
            float: Evaluation result
            
        Raises:
            ValueError: If expression is invalid
        """
        # Basic safety check
        allowed_chars = set('0123456789.+-*/() ')
        if not all(c in allowed_chars for c in expression):
            raise ValueError("Invalid characters in expression")
        
        # Convert ÷ to / for eval
        expression = expression.replace('÷', '/')
        
        # Evaluate
        return eval(expression, {"__builtins__": {}}, {})
    
    def format_result(self, result):
        """
        Format calculation result
        
        Args:
            result: Raw result value
            
        Returns:
            str: Formatted result string
        """
        # Handle integers
        if isinstance(result, int) or result.is_integer():
            return str(int(result))
        
        # Handle floats - limit decimal places
        if isinstance(result, float):
            # Remove trailing zeros
            formatted = f"{result:.10f}".rstrip('0').rstrip('.')
            return formatted
        
        return str(result)
    
    def clear_all(self):
        """Clear all calculator state"""
        self.current_input = "0"
        self.previous_result = ""
        self.operation = ""
        self.waiting_for_operand = False
        self.update_display()
    
    def clear_entry(self):
        """Clear current entry only"""
        self.current_input = "0"
        self.update_display()
    
    def backspace(self):
        """Remove last character from current input"""
        if len(self.current_input) > 1:
            self.current_input = self.current_input[:-1]
        else:
            self.current_input = "0"
        
        self.update_display()
    
    def toggle_sign(self):
        """Toggle sign of current input"""
        if self.current_input and self.current_input != "0":
            if self.current_input[0] == '-':
                self.current_input = self.current_input[1:]
            else:
                self.current_input = '-' + self.current_input
        
        self.update_display()
    
    def percentage(self):
        """Convert current input to percentage"""
        try:
            value = float(self.current_input) / 100
            self.current_input = self.format_result(value)
        except ValueError:
            self.current_input = "Error"
        
        self.update_display()
    
    def update_display(self, show_operation=False):
        """
        Update calculator display
        
        Args:
            show_operation: Whether to show operation in previous display
        """
        # Update current input display
        self.display_label.config(text=self.current_input)
        
        # Update previous display
        if self.previous_result and self.operation:
            op_symbol = self.operation
            self.previous_label.config(text=f"{self.previous_result} {op_symbol}")
        else:
            self.previous_label.config(text="")
    
    def setup_keyboard_bindings(self):
        """Setup keyboard event bindings"""
        # Number keys
        for digit in '0123456789':
            self.root.bind(digit, lambda e, d=digit: self.input_digit(d))
        
        # Decimal point
        self.root.bind('.', lambda e: self.input_digit('.'))
        
        # Operators
        self.root.bind('+', lambda e: self.set_operation('+'))
        self.root.bind('-', lambda e: self.set_operation('−'))
        self.root.bind('*', lambda e: self.set_operation('×'))
        self.root.bind('/', lambda e: self.set_operation('/'))
        
        # Special keys
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<Escape>', lambda e: self.clear_all())
        self.root.bind('<BackSpace>', lambda e: self.backspace())
        self.root.bind('%', lambda e: self.percentage())
        
        # Prevent default behavior for bound keys
        self.root.bind('<Key>', self.prevent_default)
    
    def prevent_default(self, event):
        """Prevent default behavior for bound keys"""
        if event.char in '0123456789.+-*/%':
            return "break"
        elif event.keysym in ['Return', 'Escape', 'BackSpace']:
            return "break"


def main():
    """
    Main function to launch the calculator application
    """
    # Create main window
    root = tk.Tk()
    
    # Create calculator instance
    calculator = Calculator(root)
    
    # Run application
    root.mainloop()


if __name__ == "__main__":
    # Entry point
    main()
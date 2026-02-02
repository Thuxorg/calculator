Modern Python Calculator
A sleek, feature-rich calculator application built with Python's Tkinter library. Designed with a modern dark theme inspired by iOS/macOS calculators, this application supports both mouse and keyboard input for seamless calculations.



✨ Features
🎨 Beautiful Interface
Dark theme with color-coded buttons

Dual-line display (history + current input)

Responsive hover effects

Clean, grid-based layout (400x600)

Professional typography (Arial font family)

➕ Mathematical Operations
Basic Arithmetic: Addition (+), Subtraction (−), Multiplication (×), Division (/)

Special Functions:

Percentage calculations (%)

Sign toggle (±)

Decimal point support

Utility Functions:

Clear All (C)

Backspace (⌫)

Error handling for invalid operations

⌨️ Dual Input Methods
Mouse/Touch: Full button interface

Keyboard Support:

Numbers: 0-9

Operators: +, -, *, /

Special Keys: Enter (=), Escape (C), Backspace (⌫), %

Full keyboard navigation support

📱 Smart Display
Upper line: Shows previous operation and result

Lower line: Shows current input (defaults to "0")

Dynamic updating during calculation flow

Automatic formatting (removes trailing zeros)

🚀 Installation & Usage
Prerequisites
Python 3.6 or higher

Tkinter (usually comes with Python)

Quick Start
bash
# Clone or download the calculator.py file
# Run the application
python calculator.py
Direct Execution
python
# Simply run the main file
if __name__ == "__main__":
    main()
🎯 How to Use
Basic Calculation Example:
Enter: 15 + 7

Upper display shows: 15 +

Lower display shows: 7

Press: = or Enter

Result: 22

Keyboard Shortcuts:
Key	Function
0-9	Number input
+ - * /	Arithmetic operations
Enter or =	Calculate result
Escape	Clear all
Backspace	Delete last character
%	Percentage
.	Decimal point
Mouse Operations:
Click any button to perform its function

Orange buttons: Operators (=, +, −, ×, /)

Gray buttons: Special functions (C, ⌫, %, ±)

Dark gray buttons: Numbers (0-9, .)

🏗️ Project Structure
text
calculator.py
├── Calculator Class
│   ├── __init__()          # Initialize calculator
│   ├── create_display()    # Create UI display
│   ├── create_buttons()    # Build button grid
│   ├── button_click()      # Handle button presses
│   ├── calculate()         # Perform calculations
│   ├── update_display()    # Refresh UI
│   └── key_press()         # Handle keyboard input
└── Main Function
    └── main()              # Launch application
🔧 Technical Details
Color Scheme:
Element	Color	Hex
Background	Dark Gray	#2b2b2b
Number Buttons	Gray	#333333
Operator Buttons	Orange	#ff9500
Special Buttons	Light Gray	#a6a6a6
Text	White/Black	#ffffff / #000000
Button Layout:
text
┌─────┬─────┬─────┬─────┐
│  C  │  ⌫  │  %  │  /  │
├─────┼─────┼─────┼─────┤
│  7  │  8  │  9  │  ×  │
├─────┼─────┼─────┼─────┤
│  4  │  5  │  6  │  −  │
├─────┼─────┼─────┼─────┤
│  1  │  2  │  3  │  +  │
├─────┼─────┼─────┼─────┤
│  ±  │  0  │  .  │  =  │
└─────┴─────┴─────┴─────┘
📦 Dependencies
Python Standard Library Only:

tkinter - GUI framework

No external packages required

🛠️ Development & Extensions
Adding New Features:
python
# Example: Adding memory function
def memory_add(self):
    if self.current_input:
        self.memory = float(self.current_input)

# Example: Adding square root
def square_root(self):
    if self.current_input:
        self.current_input = str(math.sqrt(float(self.current_input)))
Planned Enhancements:
Scientific functions (sin, cos, tan, log)

Memory functions (M+, M-, MR, MC)

History panel

Theme switching (light/dark mode)

Copy/paste support

Unit converter

⚠️ Security Note
⚠️ Current Implementation: Uses Python's eval() function for calculations.

✅ Safety: This is safe in this context because:

Only processes numeric input

Only allows mathematical operators

No external or user-defined code execution

Input is sanitized before evaluation

🔒 For Production: Consider replacing eval() with a safer alternative like ast.literal_eval() or a custom parser.

🧪 Testing
Run the calculator and test these scenarios:

bash
# Test basic operations
python calculator.py

# Test cases to verify:
1. 123 + 456 = 579
2. 15 * 3 = 45
3. 100 / 4 = 25
4. 50 ± = -50 (sign toggle)
5. 25 % = 0.25 (percentage)
6. Error handling: 5 / 0 = Error
🤝 Contributing
Contributions are welcome! Here's how:

Fork the repository

Create a feature branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add some AmazingFeature')

Push to the branch (git push origin feature/AmazingFeature)

Open a Pull Request

Development Guidelines:
Follow PEP 8 style guide

Add comments for new functions

Test changes thoroughly

Update documentation as needed

📄 License
This project is open source and available under the MIT License.

🙏 Acknowledgments
Inspired by modern calculator designs (iOS/macOS)

Built with Python's Tkinter library

Thanks to all contributors and testers

📞 Support
For issues, questions, or suggestions:

Check existing issues

Create a new issue with detailed description

Include steps to reproduce if reporting a bug

Happy Calculating! 🎯

Built with ❤️ using Python & Tkinte
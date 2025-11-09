# 🐍 Python Interpreter IDE

A lightweight, feature-rich Python IDE built with PyQt5 that provides syntax highlighting, auto-indentation, and a built-in Python interpreter - all in a sleek dark-themed interface.

![Python](https://img.shields.io/badge/python-3.6+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📋 Table of Contents

- [Features](#-features)
- [Screenshots](#-screenshots)
- [Installation](#-installation)
- [Usage](#-usage)
- [Features in Detail](#-features-in-detail)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Keyboard Shortcuts](#-keyboard-shortcuts)
- [Customization](#-customization)
- [Troubleshooting](#-troubleshooting)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

### 🎨 Code Editor
- ✅ **Syntax Highlighting** - Color-coded Python syntax
- ✅ **Auto-Indentation** - Smart indentation after colons
- ✅ **Dark Theme** - Easy on the eyes with VS Code-inspired colors
- ✅ **Line Wrapping** - Handles long lines gracefully
- ✅ **Monospace Font** - Consolas font for clear code display

### 🚀 Interpreter
- ✅ **Real-time Execution** - Run Python code instantly
- ✅ **Persistent Context** - Variables persist across executions
- ✅ **Error Handling** - Clear error messages with tracebacks
- ✅ **Expression Evaluation** - Displays results of expressions
- ✅ **Output Capture** - Captures stdout, stderr, and return values

### 💾 File Management
- ✅ **Save Code** - Save your Python scripts (.py files)
- ✅ **Load Code** - Open existing Python files
- ✅ **Clear Output** - Clean output window with one click
- ✅ **Resizable Panels** - Adjustable code/output split

### 🎯 Syntax Features
- **Keywords**: `if`, `else`, `for`, `while`, `def`, `class`, etc. (Blue)
- **Strings**: Text in quotes (Orange)
- **Numbers**: Numeric literals (Green)
- **Comments**: Lines starting with `#` (Green)
- **Functions**: Function names (Yellow)
- **Decorators**: `@property`, `@staticmethod`, etc. (Purple)
- **Self**: The `self` keyword (Italic Blue)

## 📸 Screenshots

### Main Interface
```
┌─────────────────────────────────────────────────────┐
│  Python Interpreter                            ─ □ ×│
├─────────────────────────────────────────────────────┤
│ Code:                                               │
│ ┌─────────────────────────────────────────────────┐│
│ │ def greet(name):                                ││
│ │     print(f"Hello, {name}!")                    ││
│ │                                                 ││
│ │ greet("World")                                  ││
│ │                                                 ││
│ └─────────────────────────────────────────────────┘│
│ ┌─────────────────────────────────────────────────┐│
│ │ Hello, World!                                   ││
│ │                                                 ││
│ └─────────────────────────────────────────────────┘│
│ [ Run ] [ Clear ] [ Save ] [ Load ]                │
└─────────────────────────────────────────────────────┘
```

## 🔧 Installation

### Prerequisites

- **Python 3.6 or higher**
- **PyQt5 library**
- **Pygments** (for syntax highlighting support)

### Step 1: Clone or Download

```bash
# Clone repository
git clone https://github.com/yourusername/python-ide.git
cd python-ide

# Or download the files directly
```

### Step 2: Install Dependencies

```bash
pip install PyQt5 pygments
```

Or use requirements.txt:

```bash
pip install -r requirements.txt
```

### Step 3: Verify Project Structure

```
python-ide/
├── main.py                          # Entry point
├── gui/
│   ├── __init__.py
│   └── main_window.py              # GUI components
├── interpreter/
│   ├── __init__.py
│   └── python_interpreter.py       # Execution engine
└── README.md                        # This file
```

### Step 4: Run the Application

```bash
python main.py
```

## 🚀 Usage

### Basic Usage

1. **Start the IDE**:
   ```bash
   python main.py
   ```

2. **Write Python Code**:
   - Type or paste your Python code in the top editor panel
   - Syntax highlighting appears automatically

3. **Run Your Code**:
   - Click the "Run" button or press the button
   - Output appears in the bottom panel

4. **Save Your Work**:
   - Click "Save" to save your code as a .py file
   - Click "Load" to open existing Python files

### Example Code Snippets

#### Simple Print
```python
print("Hello, Python IDE!")
print("This is awesome!")
```

#### Variables and Math
```python
x = 10
y = 20
result = x + y
print(f"The sum is: {result}")
```

#### Functions
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

for i in range(10):
    print(fibonacci(i), end=" ")
```

#### Classes
```python
class Calculator:
    def add(self, a, b):
        return a + b
    
    def multiply(self, a, b):
        return a * b

calc = Calculator()
print(calc.add(5, 3))
print(calc.multiply(4, 7))
```

#### List Comprehensions
```python
numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(squares)
```

## 🎯 Features in Detail

### 1. Syntax Highlighting

The IDE automatically highlights Python syntax using a color scheme inspired by VS Code:

| Element | Color | Example |
|---------|-------|---------|
| Keywords | Blue (#569CD6) | `if`, `for`, `def`, `class` |
| Strings | Orange (#CE9178) | `"hello"`, `'world'` |
| Numbers | Green (#B5CEA8) | `42`, `3.14`, `0xFF` |
| Comments | Green (#6A9955) | `# This is a comment` |
| Functions | Yellow (#DCDCAA) | `print()`, `len()` |
| Decorators | Purple (#C586C0) | `@property` |
| self | Italic Blue | `self.value` |

### 2. Auto-Indentation

The editor automatically indents code when you press Enter after lines ending with `:`:

```python
# Type this and press Enter:
if True:
    # Cursor automatically indents here
```

Triggered by:
- `if` statements
- `for` and `while` loops
- `def` function definitions
- `class` declarations
- `try/except/finally` blocks
- `with` statements

### 3. Python Interpreter Engine

The custom interpreter:
- **Maintains State**: Variables persist across runs
- **Captures Output**: Gets stdout and stderr
- **Handles Errors**: Shows full traceback for debugging
- **Evaluates Expressions**: Shows results of calculations

#### Example of State Persistence:

```python
# First run:
x = 10
print(x)  # Output: 10

# Second run (without clearing):
print(x + 5)  # Output: 15 (x is still 10)
```

### 4. File Operations

#### Save Code
- Click "Save" button
- Choose location and filename
- Saves as `.py` file
- Preserves all formatting and indentation

#### Load Code
- Click "Load" button
- Select a Python file
- Code appears in editor
- Syntax highlighting applied automatically

### 5. Resizable Panels

Drag the splitter between code editor and output area to adjust sizes according to your needs.

## 📁 Project Structure

```
python-ide/
│
├── main.py                          # Application entry point
│   └── Initializes QApplication
│   └── Creates and shows MainWindow
│
├── gui/
│   ├── __init__.py                  # Package marker
│   └── main_window.py               # GUI components
│       ├── PythonHighlighter        # Syntax highlighting
│       ├── CodeEditor               # Custom text editor
│       └── MainWindow               # Main window class
│
├── interpreter/
│   ├── __init__.py                  # Package marker
│   └── python_interpreter.py       # Execution engine
│       └── PythonInterpreter        # Code execution class
│
└── README.md                        # Documentation
```

### Component Breakdown

#### `main.py`
```python
# Entry point - creates Qt application
app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())
```

#### `main_window.py`
- **PythonHighlighter**: Applies syntax coloring using regex patterns
- **CodeEditor**: Custom QTextEdit with auto-indentation
- **MainWindow**: Main GUI with all controls and layout

#### `python_interpreter.py`
- **PythonInterpreter**: Executes Python code safely
  - Uses `compile()` for syntax checking
  - Uses `eval()` for expressions
  - Uses `exec()` for statements
  - Captures all output streams

## 🔨 How It Works

### Execution Flow

```
User Input (Code Editor)
        ↓
    Run Button Clicked
        ↓
    MainWindow.run_code()
        ↓
    PythonInterpreter.execute()
        ↓
    ┌─────────────────────┐
    │ Capture stdout/stderr│
    └─────────────────────┘
        ↓
    ┌─────────────────────┐
    │ Try compile as eval │
    │ (for expressions)   │
    └─────────────────────┘
        ↓ (if fails)
    ┌─────────────────────┐
    │ Compile as exec     │
    │ (for statements)    │
    └─────────────────────┘
        ↓
    ┌─────────────────────┐
    │ Execute code        │
    │ (in isolated scope) │
    └─────────────────────┘
        ↓
    ┌─────────────────────┐
    │ Collect all output  │
    │ (stdout + stderr)   │
    └─────────────────────┘
        ↓
    Display in Output Area
```

### Syntax Highlighting Process

```
Text Changed in Editor
        ↓
    highlightBlock() called
        ↓
    For each highlighting rule:
        ├─ Find pattern matches
        ├─ Apply color format
        └─ Continue to next rule
        ↓
    Rendered with colors
```

### State Management

```python
# Interpreter maintains two dictionaries:
self.globals = {
    '__name__': '__main__',
    '__builtins__': __builtins__
}
self.locals = {}

# Variables defined in code are stored here
# They persist across multiple executions
```

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Save file (when focused on editor) |
| `Ctrl+O` | Open file (when focused on editor) |
| `Enter` after `:` | Auto-indent next line |
| `Ctrl+A` | Select all text |
| `Ctrl+C` | Copy selected text |
| `Ctrl+V` | Paste text |
| `Ctrl+Z` | Undo |
| `Ctrl+Y` | Redo |

## 🎨 Customization

### Changing Colors

Edit `main_window.py` in the `PythonHighlighter` class:

```python
# Example: Change keyword color from blue to red
keyword_format = QTextCharFormat()
keyword_format.setForeground(QColor("#FF0000"))  # Red
```

### Changing Font

Edit in `MainWindow.initUI()`:

```python
# Change font family and size
self.code_editor.setFont(QFont("Courier New", 12))
self.output_area.setFont(QFont("Courier New", 12))
```

### Adjusting Auto-Indent Size

Edit in `CodeEditor.__init__()`:

```python
self.indent_size = 2  # Change from 4 to 2 spaces
```

### Adding More Keywords

Add to the `keywords` list in `PythonHighlighter`:

```python
keywords = [
    # ... existing keywords ...
    "async", "await", "match", "case"  # Add new keywords
]
```

## 🐛 Troubleshooting

### Issue: Application won't start

**Error**: `ModuleNotFoundError: No module named 'PyQt5'`

**Solution**:
```bash
pip install PyQt5
```

---

**Error**: `No module named 'gui'` or `No module named 'interpreter'`

**Solution**: Ensure you have `__init__.py` files in both directories:
```bash
touch gui/__init__.py
touch interpreter/__init__.py
```

Or create them manually (can be empty files).

---

### Issue: Syntax highlighting not working

**Solution**: Check if Pygments is installed:
```bash
pip install pygments
```

Note: The current implementation doesn't heavily rely on Pygments, but it's imported.

---

### Issue: Code doesn't execute

**Problem**: Nothing happens when clicking "Run"

**Solutions**:
1. Check if there are syntax errors in your code
2. Look at the output panel for error messages
3. Try simple code first: `print("test")`

---

### Issue: Variables not persisting

**Problem**: Variables defined in one run aren't available in the next

**Solution**: This is actually normal behavior. Click "Clear" to reset the interpreter state if needed, otherwise variables should persist.

---

### Issue: Output not showing

**Problem**: Code runs but no output appears

**Solutions**:
1. Make sure you're using `print()` statements
2. Check if the output panel is resized too small
3. Try: `print("test")` to verify output is working

---

### Issue: File save/load not working

**Problem**: Buttons don't respond or dialog doesn't appear

**Solution**:
- Make sure you have write permissions in the directory
- On Linux, you may need to install Qt platform plugins:
  ```bash
  sudo apt-get install python3-pyqt5.qtx11extras
  ```

## 🚀 Future Enhancements

### Planned Features
- [ ] **Line Numbers** - Display line numbers in the editor
- [ ] **Find & Replace** - Search and replace functionality
- [ ] **Multiple Tabs** - Work on multiple files simultaneously
- [ ] **Code Completion** - Auto-complete suggestions
- [ ] **Debugger** - Step-through debugging
- [ ] **Themes** - Multiple color themes (Light/Dark)
- [ ] **Bracket Matching** - Highlight matching brackets
- [ ] **Code Folding** - Collapse/expand code blocks
- [ ] **Terminal** - Integrated terminal window
- [ ] **Git Integration** - Version control support

### Advanced Features
- [ ] **Virtual Environment Support** - Use project-specific venvs
- [ ] **Package Manager** - Install packages from UI
- [ ] **Linting** - Real-time code quality checks (pylint, flake8)
- [ ] **Formatting** - Auto-format with black/autopep8
- [ ] **Testing** - Run unit tests from IDE
- [ ] **Profiling** - Performance analysis tools
- [ ] **Documentation** - Hover for docstrings
- [ ] **Jupyter Integration** - Run Jupyter cells

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Easy Contributions
- [ ] Add more syntax highlighting patterns
- [ ] Improve color schemes
- [ ] Add keyboard shortcuts
- [ ] Write documentation
- [ ] Report bugs

### Medium Contributions
- [ ] Implement line numbers
- [ ] Add find & replace
- [ ] Create additional themes
- [ ] Improve auto-indentation logic
- [ ] Add bracket matching

### Advanced Contributions
- [ ] Build code completion engine
- [ ] Implement debugger
- [ ] Add plugin system
- [ ] Create multiple file tabs
- [ ] Integrate linting tools

### How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/NewFeature`
3. Make your changes
4. Test thoroughly
5. Commit: `git commit -m 'Add NewFeature'`
6. Push: `git push origin feature/NewFeature`
7. Open a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/python-ide.git
cd python-ide

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests (if available)
python -m pytest tests/

# Run the application
python main.py
```

## 📝 License

This project is licensed under the MIT License:

```
MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🙏 Acknowledgments

- **PyQt5** - Powerful GUI framework
- **Python** - Amazing programming language
- **VS Code** - Color scheme inspiration
- The open-source community


## 🎓 Learning Resources

### PyQt5 Tutorials
- [PyQt5 Tutorial](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Python PyQt5 Tutorial](https://pythonspot.com/pyqt5/)
- [Qt Documentation](https://doc.qt.io/)

### Python Development
- [Python Official Docs](https://docs.python.org/3/)
- [Real Python](https://realpython.com/)
- [Python Tutorial](https://www.python-tutorial.org/)

## 💡 Tips & Tricks

### For Beginners
1. Start with simple `print()` statements
2. Use the "Clear" button to reset the interpreter
3. Save your code frequently
4. Check the output panel for errors

### For Advanced Users
1. Variables persist across runs - use this for iterative development
2. You can import any Python module
3. The interpreter has access to the full Python standard library
4. Use multi-line strings for SQL or large text blocks

### Best Practices
- Write clear, readable code
- Use meaningful variable names
- Comment your code
- Test small pieces before running large programs
- Save your work regularly
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTextEdit, QPushButton, QLabel, QSplitter, QFileDialog)
from PyQt5.QtCore import Qt, QSize, QRegExp
from PyQt5.QtGui import QFont, QKeyEvent, QTextCursor, QSyntaxHighlighter, QColor, QTextCharFormat
import sys
import os
import re
from pygments import lexers, styles
from pygments.token import Token

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from interpreter.python_interpreter import PythonInterpreter

class PythonHighlighter(QSyntaxHighlighter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.highlighting_rules = []
        
        # Keywords
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor("#569CD6"))  # Blue
        keyword_format.setFontWeight(QFont.Bold)
        keywords = [
            "and", "as", "assert", "break", "class", "continue", "def",
            "del", "elif", "else", "except", "False", "finally", "for",
            "from", "global", "if", "import", "in", "is", "lambda", "None",
            "nonlocal", "not", "or", "pass", "raise", "return", "True",
            "try", "while", "with", "yield"
        ]
        for word in keywords:
            pattern = QRegExp("\\b" + word + "\\b")
            rule = (pattern, keyword_format)
            self.highlighting_rules.append(rule)
        
        # Strings
        string_format = QTextCharFormat()
        string_format.setForeground(QColor("#CE9178"))  # Orange
        self.highlighting_rules.append((QRegExp("\".*\""), string_format))
        self.highlighting_rules.append((QRegExp("'.*'"), string_format))
        
        # Function calls
        function_format = QTextCharFormat()
        function_format.setForeground(QColor("#DCDCAA"))  # Yellow
        self.highlighting_rules.append((QRegExp("\\b[A-Za-z0-9_]+(?=\\()"), function_format))
        
        # Numbers
        number_format = QTextCharFormat()
        number_format.setForeground(QColor("#B5CEA8"))  # Green
        self.highlighting_rules.append((QRegExp("\\b[0-9]+\\b"), number_format))
        
        # Comments
        comment_format = QTextCharFormat()
        comment_format.setForeground(QColor("#6A9955"))  # Green
        self.highlighting_rules.append((QRegExp("#[^\n]*"), comment_format))
        
        # Decorators
        decorator_format = QTextCharFormat()
        decorator_format.setForeground(QColor("#C586C0"))  # Purple
        self.highlighting_rules.append((QRegExp("@[A-Za-z0-9_]+"), decorator_format))
        
        # Self
        self_format = QTextCharFormat()
        self_format.setForeground(QColor("#569CD6"))  # Blue
        self_format.setFontItalic(True)
        self.highlighting_rules.append((QRegExp("\\bself\\b"), self_format))
        
    def highlightBlock(self, text):
        for pattern, format in self.highlighting_rules:
            expression = QRegExp(pattern)
            index = expression.indexIn(text)
            while index >= 0:
                length = expression.matchedLength()
                self.setFormat(index, length, format)
                index = expression.indexIn(text, index + length)

class CodeEditor(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.indent_size = 4
        self.auto_indent_triggers = ["if", "else:", "elif", "for", "while", "def", "class", "try:", "except:", "finally:", "with"]
        
    def keyPressEvent(self, event):
        # Handle Enter key for auto-indentation
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            self.handleEnterKey()
            return
        # Handle colon key for auto-indentation
        elif event.key() == Qt.Key_Colon:
            super().keyPressEvent(event)
            cursor = self.textCursor()
            block_text = cursor.block().text()
            for trigger in self.auto_indent_triggers:
                if block_text.strip().startswith(trigger) and block_text.strip().endswith(':'):
                    self.insertPlainText('\n' + ' ' * self.indent_size)
                    return
        else:
            super().keyPressEvent(event)
    
    def handleEnterKey(self):
        cursor = self.textCursor()
        block = cursor.block()
        text = block.text()
        
        # Get the indentation of the current line
        indentation = self.getIndentation(text)
        
        # Check if the line ends with a colon (indicating a new block)
        if text.strip().endswith(':'):
            # Add extra indentation for new block
            indentation += ' ' * self.indent_size
        
        # Insert new line with proper indentation
        self.insertPlainText('\n' + indentation)
    
    def getIndentation(self, text):
        # Calculate the whitespace at the beginning of the line
        match = re.match(r'^(\s*)', text)
        if match:
            return match.group(1)
        return ''

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.interpreter = PythonInterpreter()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("Python Interpreter")
        self.setMinimumSize(QSize(800, 600))
        
        # Main layout
        main_widget = QWidget()
        main_layout = QVBoxLayout(main_widget)
        
        # Create splitter for code and output areas
        splitter = QSplitter(Qt.Vertical)
        
        # Code editor area
        self.code_editor = CodeEditor()
        self.code_editor.setFont(QFont("Consolas", 11))
        self.code_editor.setStyleSheet("background-color: #1E1E1E; color: #D4D4D4;")
        
        # Apply syntax highlighting
        self.highlighter = PythonHighlighter(self.code_editor.document())
        
        # Output area
        self.output_area = QTextEdit()
        self.output_area.setFont(QFont("Consolas", 11))
        self.output_area.setStyleSheet("background-color: #1E1E1E; color: #D4D4D4;")
        self.output_area.setReadOnly(True)
        
        # Add widgets to splitter
        splitter.addWidget(self.code_editor)
        splitter.addWidget(self.output_area)
        splitter.setSizes([400, 200])
        
        # Button layout
        button_layout = QHBoxLayout()
        
        # Run button
        self.run_button = QPushButton("Run")
        self.run_button.clicked.connect(self.run_code)
        
        # Clear button
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_output)
        
        # Save button
        self.save_button = QPushButton("Save")
        self.save_button.clicked.connect(self.save_code)
        
        # Load button
        self.load_button = QPushButton("Load")
        self.load_button.clicked.connect(self.load_code)
        
        # Add buttons to layout
        button_layout.addWidget(self.run_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.load_button)
        
        # Add widgets to main layout
        main_layout.addWidget(QLabel("Code:"))
        main_layout.addWidget(splitter)
        main_layout.addLayout(button_layout)
        
        self.setCentralWidget(main_widget)
        
    def run_code(self):
        code = self.code_editor.toPlainText()
        result = self.interpreter.execute(code)
        self.output_area.append(result)
        
    def clear_output(self):
        self.output_area.clear()
        
    def save_code(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Python File", "", "Python Files (*.py)")
        if file_path:
            with open(file_path, 'w') as file:
                file.write(self.code_editor.toPlainText())
                
    def load_code(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open Python File", "", "Python Files (*.py)")
        if file_path:
            with open(file_path, 'r') as file:
                self.code_editor.setText(file.read())
import sys
import io
import traceback
import contextlib

class PythonInterpreter:
    def __init__(self):
        self.locals = {}
        self.globals = {
            '__name__': '__main__',
            '__builtins__': __builtins__
        }
        
    def execute(self, code):
        """
        Execute the given Python code and return the output.
        
        Args:
            code (str): Python code to execute
            
        Returns:
            str: Output from the execution (stdout, stderr, or result)
        """
        # Capture stdout and stderr
        stdout = io.StringIO()
        stderr = io.StringIO()
        
        # Store the result of the execution
        result = None
        
        # Execute the code and capture output
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try:
                # Try to compile as an expression (for single line inputs that return a value)
                try:
                    compiled_code = compile(code, '<input>', 'eval')
                    result = eval(compiled_code, self.globals, self.locals)
                except SyntaxError:
                    # If it's not a valid expression, compile as a statement
                    compiled_code = compile(code, '<input>', 'exec')
                    exec(compiled_code, self.globals, self.locals)
            except Exception:
                # Get the traceback
                traceback.print_exc()
        
        # Collect all output
        output = ""
        
        # Add stdout if any
        stdout_output = stdout.getvalue()
        if stdout_output:
            output += stdout_output
        
        # Add stderr if any
        stderr_output = stderr.getvalue()
        if stderr_output:
            output += stderr_output
        
        # Add result if any and no other output
        if result is not None and not output:
            output += repr(result)
        
        return output